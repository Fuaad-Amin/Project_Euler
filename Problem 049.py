from sympy import isprime
import itertools

def get_permutations_builtin(string):
    return list(set(''.join(p) for p in itertools.permutations(string)))

def exists_sequence(nums):
    if len(nums)<3:
        return False
    nums.sort()
    n=len(nums)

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

for i in range(1000, 9999):
    if isprime(i) == False:
        continue
    prime_list=[]
    for prime in get_permutations_builtin(str(i)):
        if prime[0] != '0' and isprime(int(prime)):
            prime_list.append(int(prime))

    if i == min(prime_list) and exists_sequence(prime_list):
        print(prime_list)