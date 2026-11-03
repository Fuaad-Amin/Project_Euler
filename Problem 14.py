cache = {}
def collatz(n):
    if n in cache:
        return cache[n]
    start = n
    count = 0
    while n != 1:
        if n in cache:
            count += cache[n]
            break
        if n % 2 == 1:
            n = (3*n+1)//2
            count += 2
        if n % 2 == 0:
            n = n//2
            count += 1
    cache[start]=count
    return(count)


for i in range(2,1000000):
    (collatz(i))
print(f"{max(cache, key=cache.get)},{max(cache.values())}")


# cache = {}

# def collatz(n):
#     path = []
#     while n not in cache:
#         path.append(n)
#         if n % 2:
#             n = 3*n + 1
#         else:
#             n //= 2
#     count = cache[n]
#     for x in reversed(path):
#         count += 1
#         cache[x] = count
#     return count

# for i in range(2,1000000):
#     (collatz(i))
# print(f"{max(cache, key=cache.get)},{max(cache.values())}")