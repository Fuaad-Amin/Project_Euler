
# Below we have a botched memoization technique where I used an array instead of a dictionary... Not sure why I did that but it works 

Fibs=[1,1]

def Calc_fib(n):
    if n < len(Fibs):
        return Fibs[n]
    else:
        result = Calc_fib(n-1) + Calc_fib(n-2)
        Fibs.append(result)
        return result
i=1
while Fibs[-1] < 4000000:
    i+=1
    Calc_fib(i)

sum = 0

for i in Fibs:
    if i % 2 == 0:
        sum += i
print(sum)

