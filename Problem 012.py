import math

# We have a function that counts the amount of divisors and a function that provides the n'th triangular number and than iterates. There's definitely a simpler way if we consider the number of factors i and i+1 have. But brute force works too

def count_divisors(n):
    if n <= 0:
        return 0
    count = 0
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            if i * i == n:
                count += 1
            else:
                count += 2 
    return count

def triangle_number(k):
    return int(k * (k + 1) * 0.5)

for i in range(2, 1000000):
    t = triangle_number(i)
    # print(f"{t}: {count_divisors(t)}")
    if count_divisors(t) > 500:
        print(i * (i + 1) // 2)
        break
