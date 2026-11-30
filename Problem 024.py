# Notice that 9! = 362880
# so if the first digit is a 3, then we easily passed 3*362880 = 1,088,640
# So it must've started with a 2
# hence 2013456789 is the number we start with, the 725760th number, so 274240 to go 
# Similarly, notice that 8! = 40320
# so if the first digit is a 7, then we easily passed 7*40320 = 282240
# So it must've started with a 7 (normally it would've started with a 6 but we eliminated 2, so we start with a 7)
# continue this logic down through every digit and we see our number is
# 2783915460
# Now people have worked this out by hand. But I'm a sucker for one-liners so here's my solution

from itertools import permutations, islice

perm = next(islice(permutations("0123456789"), 999999, None))
print("".join(perm))