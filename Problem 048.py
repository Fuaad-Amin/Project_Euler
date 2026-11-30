total = 0

for i in range(1,1000 + 1):
    total += pow(i,i,10**11)

print(total % 10**10)

# 9110846700