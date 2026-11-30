from sympy import primerange

seen = set()

# We just generate every number in the form a^2 + b^3 + c^4 and then add it to a set which automatically removes duplicates

for a in primerange(int((50*10**6)**0.5)):
    for b in primerange(int((50*10**6)**(1/3))):
        for c in primerange(int((50*10**6)**0.25)):
            sum = a**2+b**3+c**4
            if sum < 50*10**6:
                seen.add(sum)

print(len(seen))