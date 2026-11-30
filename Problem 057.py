numerators = {0:1, 1:3, 2:7, 3:17}
denominators = {0:1, 1:2, 2:5, 3:12}

# You notice that the numerators and denominators have a recursive formula, There is definitely a simpler way to represent this exact idea but I'm too drunk to fix it.

def n_th_numerator(n):
    if n not in numerators:
        numerators[n] = n_th_denominator(n) + n_th_denominator(n-1)
    return numerators[n]
        

def n_th_denominator(n):
    if n not in denominators:
        denominators[n] = n_th_numerator(n-1) + n_th_denominator(n-1)
    return denominators[n]

total = 0

for i in range(1,1000 + 1):
    if len(str(n_th_numerator(i))) > len(str(n_th_denominator(i))):
        total+=1
print(total)