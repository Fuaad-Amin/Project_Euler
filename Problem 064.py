from math import isqrt

def continued_fraction(S,seen,m,d,a):
    initial = isqrt(S)

    # Perfect squares have no periodic continued fraction.
    if initial**2 == S:
        return 0

    if seen is None:
        seen = set()
    if a is None:
        a = initial

    # Recurrence relations for the continued fraction of sqrt(S).
    m = d*a - m
    d = (S-m**2)//d
    a = (initial+m)//d

    # A repeated state marks the end of one complete period.
    if (m,d) in seen:
        return len(seen)
    else:
        seen.add((m,d))
        return continued_fraction(S,seen,m,d,a)

total = 0

# Compute the period length for each integer up to 10,000.
for i in range(10000 + 1):
    length = continued_fraction(i, None, 0, 1, None)
    # print(length)

    if length % 2 == 1:
        total += 1

print(total)