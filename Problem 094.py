cache_1 = {0:1, 1:5, 2:65}
cache_2 = {1:1, 2:17, 3:241}
# Yet another pell equation relation
def onemore(n):
    if n not in cache_1:
        cache_1[n] = 15*onemore(n-1) - 15*onemore(n-2) + onemore(n-3)
    return cache_1[n]

def oneless(n):
    if n not in cache_2:
        cache_2[n] = 15*oneless(n-1) - 15*oneless(n-2) +  oneless(n-3)
    return cache_2[n]

total = 0
for i in range(1, 100):
    p = 3*onemore(i) + 1
    if p > 10**9:
        break
    total += p

for i in range(2, 100):
    p = 3*oneless(i) - 1
    if p > 10**9:
        break
    total += p

print(total)