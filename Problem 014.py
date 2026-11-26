# Here we use a memoization technique that does the collatz sequence for every number below one million and counts the amount of steps. If we see a number already seen before then we stop counting and add that to the remaining count. For example since 13 takes 10 terms, then we easily know that 26 takes 11 terms.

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