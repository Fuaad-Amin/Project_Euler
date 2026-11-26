# Return every positive integer less than n that is divisible by 3 or 5.
# Here we can just use a similar version of the consecutive sum formula. That is the sum of integers from 1 to n is n*(n+1)/2

def sum_multiples(n):
    l_3 = (n//3)
    l_5 = (n//5)
    l_15 = (n//15)
    return (l_3+1)*l_3*3//2+(l_5+1)*l_5*5//2-(l_15+1)*l_15*15//2 -n

print(sum_multiples(1000))

# Here the initial version just iterates over the first 1000 numbers and checks their modulus

# def sum_multiples(n):
#     total = 0
#     i = 0
#     while i < n:
#         if i%3 == 0 or i%5 == 0:
#             total += i
#         i+=1
#     return(int(total))

# 233168