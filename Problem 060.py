# It was interesting to see that only a handful of people had a graph theory approach. I'm confident with some clever optimizations I could even bring it down to under a second, say by not checking the whole graph every time a new node gets introduced, but I think 13 seconds is pretty good.

import networkx as nx
from sympy import isprime
from sympy import sieve

def combine(a,b):
    if isprime(int(str(a)+str(b))) and isprime(int(str(b)+str(a))):
        return True
    else:
        return False


def has_complete_subgraph_nx(G, n):

    for clique in nx.find_cliques(G):
        if len(clique) >= n:
            return True, clique[:n]
    return False, []

##MAIN

all_primes = []
G = nx.Graph()

done = False


for i in sieve:
    for prime in all_primes:
        if combine(prime,i):
            G.add_edge(prime,i)
    all_primes.append(i)
    found, nodes = has_complete_subgraph_nx(G, 5)
    if found == True:
        done = True
        print(f"{nodes} {sum(nodes)}")
        # [13, 5701, 6733, 8389, 5197] 26033
        break
    if done == True:
        break