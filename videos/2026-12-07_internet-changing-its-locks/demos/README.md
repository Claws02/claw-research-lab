# Demos

All three ran in this cloud session on 2026-12-07 (exit 0). Their captured output is in `out/` (`.txt` = terminal, `.json` = the numbers used in the animation).

**Environment:** Python 3 (system), `cryptography` **50.0.1** (ships ML-KEM-768/1024 and ML-DSA-44/65/87). No other dependencies. Demo 1 is pure standard library.

```bash
pip install "cryptography>=50"        # ML-KEM / ML-DSA need a recent release
python3 demo1_hardness_curve.py      --json out/demo1_hardness_curve.json
python3 demo2_hybrid_key_exchange.py --json out/demo2_hybrid_key_exchange.json
python3 demo3_signature_sizes.py     --json out/demo3_signature_sizes.json
```

| Demo | Shows | Expected result | Status |
|---|---|---|---|
| `demo1_hardness_curve.py` | Same problem, better algorithm → cost curve drops | Trial division grows ~16× per +8 bits and gives up at 64-bit; Pollard's rho stays in ms. Times vary by machine; primes are seeded | **Tested** |
| `demo2_hybrid_key_exchange.py` | X25519 vs ML-KEM-768 vs hybrid; real wire sizes | 32/32 B, 1184/1088 B, 1216/1120 B; both sides derive equal secrets (asserted) | **Tested** |
| `demo3_signature_sizes.py` | Why PQ certificates are the hard part | P-256 65/64 B; ML-DSA-44 1312/2420 B; ML-DSA-65 1952/3309 B; ~33× auth bytes (estimate, assumptions in file) | **Tested** |

Sizes match the FIPS 203 / FIPS 204 parameter tables. Timings are this container's (4 vCPU); yours will differ.

## Lab 4: check a real site (UNTESTED here)

This container has OpenSSL 3.0.13, which predates ML-KEM in TLS. Its outbound HTTPS also goes through an agent proxy with its own CA bundle, so a handshake from here would likely measure the proxy, not the site. Run this on your laptop:

```bash
openssl version                       # need 3.5.0 or newer for X25519MLKEM768
openssl s_client -connect cloudflare.com:443 -groups X25519MLKEM768 </dev/null 2>/dev/null | grep -i -E "group|Protocol"
openssl s_client -connect yoursite.com:443  -groups X25519MLKEM768 </dev/null
```
- Predict first: hybrid or failure? If the server doesn't support the group, a `-groups X25519MLKEM768`-only handshake fails. Then retry with `-groups X25519MLKEM768:X25519` to see what it falls back to.
- In a browser: Chrome DevTools → Security (or Privacy and security) panel → Connection shows the key-exchange group.
- The exact wording of OpenSSL's "negotiated group" line wasn't verified here; look for a line naming the group.
