from sympy import isprime
import itertools

# Here, the code groups four-digit primes by their digit permutations and uses a two-pointer algorithm to search for arithmetic progressions

# Generate all unique digit permutations
def get_permutations_builtin(string):
    return list(set(''.join(p) for p in itertools.permutations(string)))

# Check for a three-term arithmetic sequence
def exists_sequence(nums):
    if len(nums)<3:
        return False
    nums.sort()
    n=len(nums)

    # Fix the middle term and initialize two pointers
    for j in range(1, n-1):
        i = j-1
        k = j+1
        while i>=0 and k<n:
            sum_ends=nums[i]+nums[k]
            target = 2*nums[j]

            if sum_ends==target:
                return True
            elif sum_ends < target:
                k+=1
            else:
                i-=1
    return False

# Iterate through four-digit prime numbers
for i in range(1000, 9999):
    if isprime(i) == False:
        continue
    prime_list=[]
    for prime in get_permutations_builtin(str(i)):
        if prime[0] != '0' and isprime(int(prime)):
            prime_list.append(int(prime))

    if i == min(prime_list) and exists_sequence(prime_list):
        print(prime_list)