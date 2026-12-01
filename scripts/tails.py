# Exact tail values for Erdős 252, k = 0 (entry #1). Run from the repository root: python3 scripts/tails.py
from fractions import Fraction
from math import isqrt
import json
def d(n):
    c=0
    for i in range(1,isqrt(n)+1):
        if n%i==0: c+= 1 if i*i==n else 2
    return c
def isprime(n): return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def tail(N, J=40):
    s=Fraction(0); den=1
    for j in range(1,J+1):
        den*=(N+j); s+=Fraction(d(N+j),den)
    return s
out={"all":[], "primes":[]}
for N in range(4,61):
    T=float(tail(N))
    out["all"].append({"N":N,"T":T,"first_bound":0.5+1/(N+1)+1/N,"np1_prime":isprime(N+1)})
for r in out["all"]:
    if r["np1_prime"]: r["short_bound"]=2/(r["N"]+1)+1/r["N"]
from mpmath import mp, mpf, factorial
mp.dps=40
out["S"]=str(+sum(mpf(d(n))/factorial(n) for n in range(1,90)))
json.dump(out,open('scripts/tails.json','w'),indent=1)
print(out["S"])
for r in out["all"]:
    if r["N"] in (4,5,6,10,12,16,18,22,28,30,40,46,52,58,60): print(r)
print(max(r["T"] for r in out["all"] if r["N"]>=6), min(r["T"] for r in out["all"]))
