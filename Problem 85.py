from math import comb

target = 2000000

def count_rectangles(Length,Width):
    return (comb(Length+1, 2))*(comb(Width+1, 2))

Length = int(((1+4*target)**0.5)/2 + 1)
Width = 1

counts={}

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

print(count_rectangles(77,36))

#77, 36, 2772