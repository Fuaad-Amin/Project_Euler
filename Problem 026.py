# I found this wonderful implementation on the OEIS and I had to use it.

from sympy import n_order, multiplicity

def A007732(n):
    remaining = n // 2**multiplicity(2, n) // 5**multiplicity(5, n)
    if remaining == 1:
        return 1
        
    return n_order(10, remaining)

    # Chai Wah Wu, Feb 07 2022

repeats = {}

for i in range(1,1000):
    repeats[i]=A007732(i)


max_index = max(repeats, key=repeats.get)
max_value = repeats[max_index]

print(f"Index: {max_index}, Max Repeat: {max_value}")
