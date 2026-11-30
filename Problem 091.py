# So here we just take the dot product with zero for every combination of points and then returning if 0 is in the set (meaning there is a right angle), and then divide by 2 to eliminate duplicates. There is a much prettier solution using modular arithmetic that grows in O(n^2) instead of my solution which is O(n^4).

import itertools
def dot_prods_with_zero(coords):
    x_1,y_1,x_2,y_2=coords
    return 0 in (x_1*x_2 + y_1*y_2, x_1*(x_2-x_1)+ y_1*(y_2-y_1), x_2*(x_2-x_1)+ y_2*(y_2-y_1))

count = 0
for i in itertools.product(range(51), repeat=4):
    if ((i[0] == 0 and i[1] == 0) or (i[2] == 0 and i[3] == 0)) or ((i[0] == i[2]) and (i[1] == i[3])):
        continue
    if dot_prods_with_zero(i):
        count+=1
print(count//2)