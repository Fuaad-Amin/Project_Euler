x , y = 15 , 6
while x + y <= 10**12:
    x , y = 5*x + 2*y - 2 , 2*x + y - 1
print(x)