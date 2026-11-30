from math import comb

target = 2000000

# The following takes a length and width and returns all rectangles using a combinatorial approach. For for every row and column, we can choose two of each and the area within them is a rectangle, hence we count every way we can choose two rows and column.

def count_rectangles(Length,Width):
    return (comb(Length+1, 2))*(comb(Width+1, 2))

# We start at the tallest possible rectangle

Length = int(((1+4*target)**0.5)/2 + 1)
Width = 1

counts={}

# We graze the curve that is really close to the target by making the grid wider and then shrinking it until it's just below the target, then we loop until the grid is longer than it is tall. We stop here to avoid recalculating the same rectangles again but with the coordinates flipped. count_rectangles(77,36) is the same as count_rectangles(36,77)

while Length > Width:
    number = count_rectangles(Length,Width)
    dif = abs(number - target)
    if number > target:
        counts[dif]=f"{Length}, {Width}, {Length * Width}"
        Length -= 1
    if number < target:
        counts[dif]=f"{Length}, {Width}, {Length * Width}"
        Width += 1
    if number == target:
        print(f"{Length}, {Width}, {Length * Width}")

print(counts[min(counts)])

# print(count_rectangles(77,36))

#77, 36, 2772