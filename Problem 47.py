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