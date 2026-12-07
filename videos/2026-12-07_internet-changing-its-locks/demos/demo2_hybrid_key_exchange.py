"""Demo 2: a hybrid post-quantum key exchange, the way browsers do it now.

Runs three key agreements with the production `cryptography` library:
  1. X25519 (classical elliptic-curve Diffie-Hellman)
  2. ML-KEM-768 (NIST FIPS 203, post-quantum KEM)
  3. Hybrid: both at once, secrets combined -- the idea behind the TLS group
     X25519MLKEM768 (IETF draft-ietf-tls-ecdhe-mlkem). An attacker must break
     BOTH to recover the session key.

The combiner here is a teaching sketch (concatenate, then HKDF). Real TLS 1.3
feeds the concatenated secret (ML-KEM secret first, then X25519) into its own
key schedule. Byte sizes printed are the real on-the-wire sizes.

Run:  python3 demo2_hybrid_key_exchange.py  [--json out.json]
"""
import json
import sys
import time

import cryptography
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import mlkem, x25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def hkdf(secret: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=None,
                info=b"claw demo hybrid").derive(secret)


def x25519_exchange():
    a = x25519.X25519PrivateKey.generate()          # browser
    b = x25519.X25519PrivateKey.generate()          # server
    a_pub = a.public_key().public_bytes_raw()        # browser -> server
    b_pub = b.public_key().public_bytes_raw()        # server -> browser
    s_browser = a.exchange(x25519.X25519PublicKey.from_public_bytes(b_pub))
    s_server = b.exchange(x25519.X25519PublicKey.from_public_bytes(a_pub))
    assert s_browser == s_server
    return s_browser, len(a_pub), len(b_pub)


def mlkem_exchange():
    dk = mlkem.MLKEM768PrivateKey.generate()          # browser keeps this
    ek = dk.public_key().public_bytes_raw()           # browser -> server (encapsulation key)
    s_server, ct = mlkem.MLKEM768PublicKey.from_public_bytes(ek).encapsulate()
    s_browser = dk.decapsulate(ct)                    # server -> browser (ciphertext)
    assert s_browser == s_server
    return s_browser, len(ek), len(ct)


def bench(fn, n=200):
    t0 = time.perf_counter()
    for _ in range(n):
        fn()
    return (time.perf_counter() - t0) / n * 1e6  # microseconds


def main():
    print(f"cryptography {cryptography.__version__}\n")
    sx, x_up, x_down = x25519_exchange()
    sk, k_up, k_down = mlkem_exchange()
    hybrid = hkdf(sk + sx)

    rows = [
        ("X25519", x_up, x_down, bench(x25519_exchange)),
        ("ML-KEM-768", k_up, k_down, bench(mlkem_exchange)),
        ("Hybrid X25519MLKEM768", x_up + k_up, x_down + k_down,
         None),
    ]
    rows[2] = (rows[2][0], rows[2][1], rows[2][2], rows[0][3] + rows[1][3])

    print(f"{'scheme':<24}{'browser->server':>16}{'server->browser':>17}{'time/exchange':>15}")
    for name, up, down, us in rows:
        print(f"{name:<24}{up:>14} B{down:>15} B{us:>12.0f} us")
    print(f"\nX25519 secret   : {sx.hex()[:32]}...")
    print(f"ML-KEM secret   : {sk.hex()[:32]}...")
    print(f"hybrid session  : {hybrid.hex()[:32]}...  (needs BOTH to recompute)")
    print(f"\nPQ costs ~{(k_up + k_down) / (x_up + x_down):.0f}x the bytes; compute is still microseconds.")

    if "--json" in sys.argv:
        out = [{"scheme": n, "up": u, "down": d, "us": round(t)} for n, u, d, t in rows]
        with open(sys.argv[sys.argv.index("--json") + 1], "w") as fh:
            json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
