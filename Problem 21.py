from sympy import divisors

def d(n):
    return (sum(divisors(n)) - n)

total_sum = 0

for i in range(2,10000):
    k = d(i)
    if k != i and d(k) == i:
        print(i)
        total_sum += i

print(total_sum)