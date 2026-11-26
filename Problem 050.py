from sympy import primerange

# First we generate all primes below one million
limit = 1000000
primes = list(primerange(2, limit))
prime_set = set(primes)

# Here, we track the longest qualifying sequence
best_prime = 0
best_length = 0

# We then iterate through all possible starting primes
for start in range(len(primes)):
    total = 0

    for end in range(start, len(primes)):
        total += primes[end]

        # Stop extending the sequence if the sum exceeds the limit
        if total >= limit:
            break

        length = end - start + 1

        # Update the best result if a longer prime sum is found
        if length > best_length and total in prime_set:
            best_prime = total
            best_length = length

    # Terminate if no longer sequence can remain below the limit
    if sum(primes[start:start + best_length + 1]) >= limit:
        break

print(f"{best_prime}: {best_length}")