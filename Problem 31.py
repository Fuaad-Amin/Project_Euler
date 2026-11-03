coins = [1, 2, 5, 10, 20, 50, 100, 200]

cache = {}

def count(n, k):
    if n == 0:
        return 1
    if n < 0 or k < 0:
        return 0

    if (n, k) not in cache:
        cache[n, k] = count(n, k-1) + count(n-coins[k], k)

    return cache[n, k]


print(count(200, 7))



# from sympy import symbols, expand

# x = symbols('x')

# a=sum((x**k for k in range(200//1 + 1)))
# b=sum((x**(2*k) for k in range(200//2 + 1)))
# c=sum((x**(5*k) for k in range(200//5 + 1)))
# d=sum((x**(10*k) for k in range(200//10 + 1)))
# e=sum((x**(20*k) for k in range(200//20 + 1)))
# f=sum((x**(50*k) for k in range(200//50 + 1)))
# g=sum((x**(100*k) for k in range(200//100 + 1)))
# h=sum((x**(200*k) for k in range(200//200 + 1)))

# result = expand(a*b*c*d*e*f*g*h)

# print(result)