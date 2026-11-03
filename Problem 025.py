cache = {1:1, 2:1}

def fib(n):
    if n not in cache:
        cache[n] = fib(n-1) + fib(n-2)
    return cache[n]

for i in range(50,5000):
    if len(str(fib(i))) >= 1000:
        print(i)
        break
