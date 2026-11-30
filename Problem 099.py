# all are integers greater than e = 2.718...
# Suppose a^b > c^d
# since the log function is monotonic, we see
# log(a^b) > log(c^d)
# By properties of logarithms
# b*log(a) > d*log(c)
# Much easier for a computer to calculate

from pathlib import Path
from math import log10

path = Path(__file__).resolve().parent / "text_files" / "0099_base_exp.txt"

def compare(list_1,list_2):
    a,b= list_1
    c,d = list_2
    result_1 = b*log10(a)
    result_2 = d*log10(c)
    return result_1 > result_2

winner = [1,1]

with open(path) as file:
    for line in file:
        coords = list(map(int, line.strip().split(",")))
        if (compare(coords,winner)):
            winner = coords

print(winner)