# Here the following code generates pythagorean triples by squaring a Gaussian integer (a complex number in the form a+bi where a and b are integers and i is the imaginary unit) until one sums to 1000

# for x in range(1,1000):
#     for y in range(1,x):
#         if (x**2-y**2) + (2*x*y) + (((x**2-y**2)**2 + (2*x*y)**2))**0.5 == 1000:
#             print((x**2-y**2)*(2*x*y)*(x**2+y**2))
#             print((x**2-y**2),(2*x*y),(x**2+y**2))

# The following code just checks every pair of numbers, and if it's a pythagorean triple, scales it up if the perimeter divides 1000.

found = False
for x in range(1,1000):
    if found == True:
        break
    for y in range(1,x):
        z = (x**2+y**2)**0.5
        if z % 1 == 0:
            if 1000 % (x+y+z) == 0:
                k = 1000 // (x+y+z)
                print(int(k*x),int(k*y),int(k*z))
                print(int(x+y+z))
                print(int(k**3*x*y*z))
                found = True
                break