from sympy import isprime

def all_lengths(n):
    def backtrack(target, target_min):
        result = []
        for i in range(target_min, int(target**0.5) + 1):
            if target % i == 0:
                result.append([i, target // i])
                for sub_factorization in backtrack(target // i, i):
                    result.append([i] + sub_factorization)
        return result
    if n <= 1:
        return set()

    d = [[n]] + backtrack(n, 2)
    return d

k = {}
for i in range(2,24001):
    if isprime(i):
        continue
    for j in all_lengths(i):
        if len(j) == 1:
            continue
        length = len(j) + i - sum(j)
        if length > 12000:
            continue
        if length not in k:
            k[length] = i
seen = set()
for key, value in k.items():
    seen.add(value)
    if key == 12000:
        break
print(sum(set(k.values())))