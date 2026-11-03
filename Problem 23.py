from sympy import divisors
def ok(n): return sum(divisors(n)) > 2*n
 # Michael S. Branicky, Aug 29 2021

abundant = set(filter(ok, range(1, 28123)))
no_twosum_abundant=set()

def two_sum_abundant_exists(n):
    return any(n-i in abundant for i in abundant)

print(sum(i for i in range(1,28124) if not two_sum_abundant_exists(i)))