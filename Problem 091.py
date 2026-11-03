import itertools
def dot_prods_with_zero(coords):
    x_1,y_1,x_2,y_2=coords
    if 0 in (x_1*x_2 + y_1*y_2,
             x_1*(x_2-x_1)+ y_1*(y_2-y_1),
             x_2*(x_2-x_1)+ y_2*(y_2-y_1)):
        return True
    else:
        return False
count = 0
for i in itertools.product(range(51), repeat=4):
    if ((i[0] == 0 and i[1] == 0) or (i[2] == 0 and i[3] == 0)) or ((i[0] == i[2]) and (i[1] == i[3])):
        continue
    if dot_prods_with_zero(i):
        count+=1
print(count//2)

# from math import gcd

# def count_triangles(N):
#     count = 3 * N**2
#     for x in range(1, N + 1):
#         for y in range(1, N + 1):
#             g = gcd(x, y)
#             dx = y // g
#             dy = x // g
#             count += min((N-x)//dx, y//dy)
#             count += min(x//dx, (N-y)//dy)
#     return count
# print(count_triangles(50))