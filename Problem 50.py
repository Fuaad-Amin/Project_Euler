from sympy import primerange

limit = 1_000_000
primes = list(primerange(2, limit))
prime_set = set(primes)

best_prime = 0
best_length = 0

for start in range(len(primes)):
    total = 0

    for end in range(start, len(primes)):
        total += primes[end]

        if total >= limit:
            break

        length = end - start + 1

        if length > best_length and total in prime_set:
            best_prime = total
            best_length = length

    if sum(primes[start:start + best_length + 1]) >= limit:
        break

print(f"{best_prime}: {best_length}")



# from sympy import isprime
# import sympy

# primes = list(sympy.primerange(1, 1000000))

# all_sums={}

# for k in range(1,100):
#     end=2+k
#     start=0+k

#     result = 2
#     largest_nonprime = 2

#     while result<1000000:
#         end +=1
#         result = sum(primes[start:end])
#         if isprime(result):
#             all_sums[result] = end - start

# best_key, best_val = max(all_sums.items(), key=lambda item: item[1])


# print(f"{best_key}: {best_val}")  