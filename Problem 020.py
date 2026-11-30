from math import factorial

# Fairly straight forward brute force. Calculate 100 factorial, put it into the digit sum function

def digit_sum(num):
    return sum(int(i) for i in str(num))

print(digit_sum(factorial(100)))