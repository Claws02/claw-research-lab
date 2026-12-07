"""Demo 3: why certificates are the hard part.

Key exchange got a drop-in PQ upgrade (demo 2). Authentication -- the
signatures inside every certificate chain -- did not. This prints real public
key and signature sizes for classical vs post-quantum signatures (ML-DSA,
NIST FIPS 204), then estimates the bytes a typical TLS handshake spends on
authentication.

Handshake estimate assumption (labelled, not measured): a server sends 2
certificates (leaf + intermediate), each carrying 1 public key + 1 signature,
plus 1 handshake signature (CertificateVerify) and ~2 SCT signatures for
Certificate Transparency. That is 2 public keys + 5 signatures. Real chains
vary.

Run:  python3 demo3_signature_sizes.py  [--json out.json]
"""
import json
import sys

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, mldsa, rsa
from cryptography.hazmat.primitives.asymmetric.padding import PKCS1v15
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

MSG = b"hello, internet"


def ecdsa(curve, h, coord):
    k = ec.generate_private_key(curve)
    der = k.sign(MSG, ec.ECDSA(h))
    r, s = decode_dss_signature(der)
    sig = 2 * coord  # raw r||s length (DER adds ~6-9 bytes)
    pub = len(k.public_key().public_bytes(serialization.Encoding.X962,
                                          serialization.PublicFormat.UncompressedPoint))
    return pub, sig


def main():
    rows = []
    rows.append(("ECDSA P-256", *ecdsa(ec.SECP256R1(), hashes.SHA256(), 32)))
    rows.append(("ECDSA P-384", *ecdsa(ec.SECP384R1(), hashes.SHA384(), 48)))
    e = ed25519.Ed25519PrivateKey.generate()
    rows.append(("Ed25519", len(e.public_key().public_bytes_raw()), len(e.sign(MSG))))
    r = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    rows.append(("RSA-2048", 256, len(r.sign(MSG, PKCS1v15(), hashes.SHA256()))))
    for name, cls in (("ML-DSA-44", mldsa.MLDSA44PrivateKey),
                      ("ML-DSA-65", mldsa.MLDSA65PrivateKey)):
        k = cls.generate()
        sig = k.sign(MSG)
        k.public_key().verify(sig, MSG)  # raises if invalid
        rows.append((name, len(k.public_key().public_bytes_raw()), len(sig)))

    print(f"{'algorithm':<13}{'public key':>12}{'signature':>11}{'~auth bytes/handshake':>24}")
    out = []
    for name, pub, sig in rows:
        est = 2 * pub + 5 * sig
        print(f"{name:<13}{pub:>10} B{sig:>9} B{est:>22,} B")
        out.append({"alg": name, "pub": pub, "sig": sig, "handshake_est": est})
    p256 = out[0]["handshake_est"]
    ml44 = next(o for o in out if o["alg"] == "ML-DSA-44")["handshake_est"]
    print(f"\nSwapping P-256 for ML-DSA-44 everywhere: ~{ml44 / p256:.0f}x more auth bytes"
          f" ({p256:,} B -> {ml44:,} B). RSA-2048 pub key = 256 B modulus (DER adds ~14 B).")
    print("That growth is why Chrome and Mozilla point to Merkle Tree Certificates.")
    if "--json" in sys.argv:
        with open(sys.argv[sys.argv.index("--json") + 1], "w") as fh:
            json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
