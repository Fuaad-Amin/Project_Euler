from math import prod

# This is a combinatorics problem. We have 20 downs, and 20 lefts. Thus we have 40! ways to arrange them. But we divide by 20! twice since LLDD and LLDD are the same when the Ds and Ls are swapped. The following returns the combinations for any given width and height.

def grid_paths(width,height):
    return (prod(i for i in range(1,width+height+1))//(prod(i for i in range(1,width+1))*prod(i for i in range(1,height+1))))


print(grid_paths(20,20))