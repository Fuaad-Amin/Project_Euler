# Again we're using memoization to calculate all the fibonacci numbers until one has over 1000 digits

cache = {1:1, 2:1}

def fib(n):
    if n not in cache:
        cache[n] = fib(n-1) + fib(n-2)
    return cache[n]

for i in range(50,5000):
    if len(str(fib(i))) >= 1000:
        print(i)
        break
