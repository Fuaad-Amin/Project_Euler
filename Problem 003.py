# Here we just check to divide by every number until our target becomes 1. Then we return all the divisors


divisors = []
target = 600851475143
i = 1
while target > 1:
    i+= 1
    if target % i == 0:
        target //= i
        divisors.append(i)

print(divisors)

# [71, 839, 1471, 6857]

# and here is a cheaty way to do it using the sympy library.

# import sympy

# print(sympy.primefactors(600851475143))