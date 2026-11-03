from itertools import combinations, permutations

def all_2_expns(a,b):
    results = [a + b, a-b, b-a, a*b]
    if b != 0:
        results.append(a / b)
    if a != 0:
        results.append(b / a)
    return results

def combine_with(c,array):
    new_array = []
    for i in array:
        new_array.extend(all_2_expns(c,i))
    return new_array

def all_epressions(a,b,c,d):
    results = []
    for a,b,c,d in permutations((a,b,c,d)):
        step_1 = all_2_expns(a,b)
        step_2=combine_with(c,step_1)
        results.extend(combine_with(d,step_2))

        for x in all_2_expns(a,b):
            for y in all_2_expns(c,d):
                results.extend(all_2_expns(x,y))
    return results

def int_filter(array):
    new_array = []
    for i in array:
        if i>0 and int(i)== i:
            new_array.append(int(i))
    return set(new_array)

standard_combos = list(combinations(range(1,10), 4))

longest = 1
winner = 1
for i in standard_combos:
    start = 1
    expression_set = int_filter(all_epressions(*i))
    while start in expression_set:
        start+= 1
    if start > longest:
        longest = start
        winner = i
print(winner)