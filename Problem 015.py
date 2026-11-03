from math import prod

def grid_paths(width,height):
    return (prod(i for i in range(1,width+height+1))//(prod(i for i in range(1,width+1))*prod(i for i in range(1,height+1))))


print(grid_paths(20,20))

# LLDLDLDDDLDLDLDDDLLLDLD