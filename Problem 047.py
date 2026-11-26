# My solution implements a modified Sieve of Eratosthenes, incrementing the distinct prime factor count of every multiple of each prime rather than marking composites. Once these counts are precomputed, I perform a linear search for the first four consecutive integers whose factor counts are all exactly four, avoiding repeated prime factorizations.

N = 200000
factors = [0] * (N + 1)

for p in range(2, N + 1):
    if factors[p] == 0:
        for multiple in range(p, N + 1, p):
            factors[multiple] += 1

for n in range(2, N - 2):
    if all(factors[n + k] == 4 for k in range(4)):
        print(n)
        break