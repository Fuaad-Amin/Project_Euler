from sympy import primerange

# Sympy is just too powerful here. You can easily program a sieve up to 1415 but one-lining this is just satisfying

print(sum(primerange(2000000)))