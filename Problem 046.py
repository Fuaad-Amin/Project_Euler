from sympy import isprime
from math import isqrt
from itertools import count

for n in count(9, 2):
    if isprime(n):
        continue

    if not any(isprime(n - 2*k*k) for k in range(1, isqrt((n-3)//2) + 1)):
        print(n)
        break

