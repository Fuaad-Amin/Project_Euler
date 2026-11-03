def solve_pell(n):
    m0=int(n**0.5)
    if m0*m0==n:
        return 0, 0
    m,d,a=0,1,m0
    p_minus2,p_minus1=1,m0
    q_minus2,q_minus1=0,1

    if p_minus1**2-n*q_minus1**2==1:
        return p_minus1, q_minus1
    while True:
        m=d*a-m
        d=(n-m*m)//d
        a=(m0+m)//d
        p=a*p_minus1+p_minus2
        q=a*q_minus1+q_minus2
        if p**2-n*q**2==1:
            return p, q
        p_minus2,p_minus1=p_minus1,p
        q_minus2,q_minus1=q_minus1,q

d=0
m = 0

for i in range(2,1000):
    (x, y) = solve_pell(i)
    if x > m:
        m = x
        d = i

print(d)

print(solve_pell(661))