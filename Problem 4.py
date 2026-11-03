# pals=[]

# for k in range(1,901):
#     i = 1000-k
#     pals.append(str(i) + str(i)[::-1])

# for i in pals:
#     for p in range (100,1000):
#         if int(i)/p == int(int(i)//p) and len(str(int(i)//p)) == 3:
#             print(i)
#             break
Found = False
for i in range(999, 99, -1):
    if Found:
        break
    pal = str(i) + str(i)[::-1]
    if int(pal) % 11 != 0:
        continue
    for p in range (100,1000):
        if int(pal) % p == 0 and int(pal)//p > 99 and int(pal)//p < 1000:
            Found = True
            print(pal)
            break
                