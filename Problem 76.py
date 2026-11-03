partition_sequence = []
cache = {}

def count_partitions(n, m):
    if n == 0:
        return 1
    if n < 0 or m <= 0:
        return 0

    if n < len(partition_sequence) and m >= n:
        return partition_sequence[n]

    if (n, m) not in cache:
        cache[n, m] = count_partitions(n-m, m) + count_partitions(n, m-1)

    return cache[n, m]


for i in range(101):
    partition_sequence.append(count_partitions(i, i))

print(partition_sequence)

# def count_partitions(n, m):
#     if n==0:
#         return 1
#     if n < 0 or m <= 0:
#         return 0
#     return count_partitions(n - m, m) + count_partitions(n, m - 1)

# for i in range(100):
#     print(i, count_partitions(i,i))