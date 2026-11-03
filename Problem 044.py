from math import isqrt

def is_pentagonal(x):
    r = isqrt(24*x + 1)
    return r*r == 24*x + 1 and r % 6 == 5

P = [n*(3*n-1)//2 for n in range(1, 10000)]
S = set(P)

candidates = []
N = len(P)

for s in range(1, 2*N-2):
    for i in range(max(0, s-N+1), (s+1)//2):
        j = s-i

        a, b = P[i], P[j]
        d = b-a

        if d in S and is_pentagonal(a+b):
            candidates.append((d, a, b))

print(candidates)
print(min(candidates) if candidates else None)