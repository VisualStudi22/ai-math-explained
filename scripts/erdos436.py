# Construction behind the short proof of Erdős 436 (k even, runs of three), entry #4.
# Run from the repository root: python3 scripts/erdos436.py
import json
from math import prod

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def square_mod(a, p):  # Euler's criterion; a is a nonzero square mod p
    return a % p != 0 and pow(a, (p - 1) // 2, p) == 1

out = {}
for N in (10, 22):
    ms = [m for m in range(1, N + 3) if m % 3 == 2]
    M = 4 * prod(ms)
    p = next(3 + t * M for t in range(1, 10**6) if is_prime(3 + t * M))
    assert all(not square_mod(m, p) for m in ms)
    first_run = next(n for n in range(1, p) if all(square_mod(n + i, p) for i in range(3)))
    out[N] = {"ms": ms, "modulus": M, "p": p, "first_run": first_run,
              "squares": [n for n in range(1, 61) if square_mod(n, p)]}
    print(N, ms, "4M =", M, "p =", p, "first run of three squares starts at", first_run)
json.dump(out, open("scripts/erdos436.json", "w"), indent=1)
