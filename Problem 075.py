# (a, b, c) => (n^2-m^2, 2mn, n^2+m^2)

# There's definitely a more simple way but I want to use Berggren's matrix tree and need to get used to BFS

from collections import deque

A = [
[1, -2, 2],
[2, -1, 2],
[2, -2, 3]
]

B = [
[1, 2, 2],
[2, 1, 2],
[2, 2, 3]
]

C = [
[-1, 2, 2],
[-2, 1, 2],
[-2, 2, 3]
]


q = deque()

q.append([3,4,5])

seen = {}

# Below we're using a breadth first search by using the matrices to generate all pythagorean triples and then adding them to the queue and only considers them if they are less than 1_500_000

while q:
    current_vec = q.popleft()
    k =sum(current_vec) 
    if k > 1_500_000:
        continue
    # print(current_vec)
    # Berggren's matrix tree
    for M in [A,B,C]:
        q.append([sum(c * v for c, v in zip(row, current_vec)) for row in M])
    total = k
    while total <= 1_500_000:
        if total in seen:
            seen[total]+=1
        else:
            seen[total] = 1
        total += k

# Just a brute force way at looking at all the triples that have exactly 1. The beauty of this approach is you can see the numbers that have exactly any amount of representations, for example 942480 and 1201200 can be represented in over 100 ways.

totals = 0

for i in seen:
    if seen[i] == 1:
        # print(i)
        totals+=1
print(totals)