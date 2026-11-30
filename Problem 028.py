# # each arm of the grid are just the outputs of degree 2 polynomials.
# # admittedly, I'm not sure where I got this bit of intuition from...

# def p_1(n):
#     return 4*n**2 - 4*n + 1

# def p_2(n):
#     return 4*n**2 - 6*n + 3

# def p_3(n):
#     return 4*n**2 - 8*n + 5

# def p_4(n):
#     return 4*n**2 - 10*n + 7

# print(sum(p_1(i) + p_2(i) + p_3(i) + p_4(i) for i in range(1,502)) - 3)

# # we can combine our functions to make the following

# print(sum(16*i**2 - 28*i + 16 for i in range(1,(1001 + 1)//2 + 1)) - 3)

# # finally we can remove all iteration and use the formulas for iterated sum and squares

# square_size = 1001
# s = (square_size + 1)//2
# print(16*(s*(s + 1)*(2*s + 1)//6) - 28*(s*(s+1)//2) + 16*s - 3)

# ## simplify 

# square_size = 1001
# s = (square_size + 1)//2
# print((16*s**3 - 18*s**2 + 14*s - 9)//3)

# # finally the ultimate optimization

print(669171001)

# 669171001