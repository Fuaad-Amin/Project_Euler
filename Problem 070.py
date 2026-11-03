# I LOVE MEMOIZATION I LOVE MEMOIZATION. I WANT TO BLOW UP MY RAM FOR FASTER COMPUTE TIMES
cache = {1: 1}

def totient(n):
    if n not in cache:
        p = 3
        while p * p <= n:
            if n % p == 0:
                break
            p += 2
        else:
            p = n
        if (n // p) % p == 0:
            cache[n] = cache[n // p] * p
        else:
            cache[n] = cache[n // p] * (p - 1)
            
    return cache[n]

winner = 21
min = 2
for k in range(3,10**7,2):
    totient_k = totient(k)
    if (k - totient_k) % 9 ==0 and k < min*totient_k:
        if sorted(str(totient_k)) == sorted(str(k)):
            if k < min*totient_k:
                min = k/totient_k
                winner = k 
print(min)
print(winner)

# 783169
# 8319823


# def totient(n):
#     target = n
#     divisors = []
#     if target % 2 == 0:
#         divisors.append(2)
#         while target % 2 == 0:
#             target //= 2

#     if target % 3 == 0:
#         divisors.append(3)
#         while target % 3 == 0:
#             target //= 3
            
#     i = 5
#     step = 2
#     while i * i <= target:
#         if target % i == 0:
#             divisors.append(i)
#             while target % i == 0:
#                 target //= i
#         i += step
#         step = 6 - step
        
#     if target > 1:
#         divisors.append(target)

#     prod = n
#     for d in divisors:
#         prod -= prod // d
        
#     return prod

# k = 1
# winner = k
# found = False
# min = 10
# while k < 10**7:
#     k+=1
#     totient_k = totient(k)
#     if (k - totient_k) % 9 ==0:
#         if sorted(str(totient_k)) == sorted(str(k)):
#             if k < min*totient_k:
#                 min = k/totient_k
#                 winner = k 
# print(min)
# print(winner)

# 783169
# 8319823