from math import isqrt

# Checking if a number is n-gonal is rather easy as there's always a formula. What is especially interesting is that for any set of polygonal numbers, there isn't a guaranteed non-trivial solution that satisfies all of them. For example there is no non-trivial 4-gon (square) and 10-gon number.

def is_hex(x):
    return isqrt(s := 8*x+1) ** 2 == s and isqrt(s) % 4 == 3

def is_pent(x):
    return isqrt(s := 24*x+1) ** 2 == s and isqrt(s) % 6 == 5


tri_nums = [n*(2*n-1) for n in range(285, 1000000)]

for i in tri_nums:
    if is_hex(i) and is_pent(i):
        print(i)
        break
