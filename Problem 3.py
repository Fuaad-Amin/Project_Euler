divisors = []
target = 600851475143
i = 1
while target > 1:
    i+= 1
    if target % i == 0:
        target //= i
        divisors.append(i)

print(divisors)



# import sympy
# target = int((600851475143)**0.5 + 1)
# divisors = []
# for i in sympy.primerange(target):
#     if 600851475143 % i == 0:
#         divisors.append(i)
# print(divisors)


