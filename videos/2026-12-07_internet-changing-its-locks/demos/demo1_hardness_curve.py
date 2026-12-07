"""Demo 1: security is a bet on how hard a math problem is.

Builds toy RSA moduli (n = p*q) of growing size and times how long it takes to
factor them with two algorithms: naive trial division and Pollard's rho.
Same problem, same computer, different algorithm -> the "cost curve" moves.
That is what a cryptanalysis advance is: a better algorithm, not a bug.

Toy sizes only (<= 64-bit n). Real RSA uses 2048+ bit n. Do not draw security
conclusions about real key sizes from this; it illustrates the shape only.

Run:  python3 demo1_hardness_curve.py  [--json out.json]
"""
import json
import math
import random
import sys
import time

random.seed(7)  # reproducible primes


def is_probable_prime(n, rounds=20):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits):
    while True:
        c = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(c):
            return c


def trial_division(n, budget_s):
    t0 = time.perf_counter()
    if n % 2 == 0:
        return 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return f
        f += 2
        if (f & 0xFFFF) == 1 and time.perf_counter() - t0 > budget_s:
            return None  # gave up
    return n


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    while True:
        x = y = random.randrange(2, n)
        c = random.randrange(1, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def timed(fn, *a):
    t0 = time.perf_counter()
    r = fn(*a)
    return r, time.perf_counter() - t0


def main():
    budget = 20.0  # seconds per trial-division attempt before giving up
    rows = []
    print(f"{'n bits':>6} | {'trial division':>16} | {'Pollard rho':>12}")
    print("-" * 42)
    for nbits in (24, 32, 40, 48, 56, 64):
        p = random_prime(nbits // 2)
        q = random_prime(nbits // 2)
        n = p * q
        f1, t1 = timed(trial_division, n, budget)
        f2, t2 = timed(pollard_rho, n)
        assert f2 in (p, q), "rho returned a wrong factor"
        td = f"{t1:10.4f} s" if f1 else f"  > {budget:.0f} s (gave up)"
        print(f"{nbits:>6} | {td:>16} | {t2:10.4f} s")
        rows.append({"bits": nbits, "trial_s": t1 if f1 else None, "rho_s": t2})
    print("\nSame numbers, same laptop. Only the algorithm changed.")
    if "--json" in sys.argv:
        with open(sys.argv[sys.argv.index("--json") + 1], "w") as fh:
            json.dump(rows, fh, indent=1)


if __name__ == "__main__":
    main()
