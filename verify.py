"""Exact time integration for any finite rational three-window trial."""
from fractions import Fraction as F
from itertools import combinations
from math import floor, ceil
import json
import sys


def need(condition):
    if not condition:
        raise ValueError("invalid or inconclusive trial")


def residues(s):
    v = [F(1)] * s
    primes = [True] * (s+1)
    for p in range(2, s+1):
        if primes[p]:
            for j in range(p+p, s+1, p):
                primes[j] = False
            if s % p == 0:
                for j in range(0, s, p):
                    v[j] *= F(p-1, p)
    total = sum(v)
    return [x/total for x in v]


def integral(bases, speeds, axis=False):
    """Three times the integral. Lines are affine pairs in increasing degree."""
    cuts = {F(0), F(1)}
    for i, j in combinations(range(len(bases)), 2):
        a, b = bases[i]-bases[j], speeds[i]-speeds[j]
        if b:
            for z in range(floor(min(a, a+b))+1, ceil(max(a, a+b))):
                cuts.add((z-a)/b)
    times = sorted(cuts)
    ans = F(0)
    for left, right in zip(times, times[1:]):
        mid = (left+right)/2
        lines = [(a-floor(a+b*mid), b) for a,b in zip(bases, speeds)]
        lines.sort(key=lambda q:q[0]+q[1]*mid)
        # The first line is identically zero.
        for (x,y),(u,v) in zip(lines, lines[1:]+[(F(1), F(0))]):
            a, b = u-x, v-y-1
            l, r = left, right
            if b > 0:
                l = max(l, -a/b)
            if b < 0:
                r = min(r, -a/b)
            if l >= r or a+b*(l+r)/2 <= 0:
                continue
            p, q = a+b*l, a+b*r
            if not axis:
                ans += (r-l)*(p*p+p*q+q*q)
            else:
                # The conditional cost for an independent third window is cubic.
                def cost(t):
                    w = a+b*t
                    return w*w*(1-t-w/3)
                ans += (r-l)*(cost(l)+4*cost((l+r)/2)+cost(r))/2
    return ans


def score(data):
    need(type(data) is list and len(data)==6 and all(type(x) is int for x in data))
    s,i,j,d,u,v=data
    need(s>=1 and 0<=i<s and 0<=j<s and d>=1)
    base = [F(0), F(i,s), F(j,s)]
    speed = [F(0), F(u,d), F(v,d)]
    for k,l in combinations(range(3),2):
        need(base[k]!=base[l] or abs(speed[k]-speed[l])>=1)
    return sum(p*integral([k*x for x in base],speed) for k,p in enumerate(residues(s)))


def verify(data):
    val=score(data)
    need(val < F("0.25965783481047799776"))
    return val


if __name__=="__main__":
    try:
        need(len(sys.argv)==2)
        with open(sys.argv[1], encoding="utf8") as f:
            print("Strict improvement",verify(json.load(f)))
    except (ValueError, TypeError, OSError, ArithmeticError) as exc:
        raise SystemExit(f"Rejected. {exc}")
