# The problem just asks for the LCM of the numbers 1 through 20.

# This just uses the math library

from math import lcm

print(lcm(*(i for i in range(1, 21))))



# i=1
# for k in (range(1, 21)):
#     if i % k > 0:
#         for j in range(1, 21):
#             if (i*j) % k == 0:
#                 i *= j
#                 break
# print(i)