total= 0
for n in range(1,4):
    total = total + n
    print("tour" ,n,"total",total)
    

for n in range(1,11):
    if n==4:
        continue 
    if n== 8:
        break
    print(n)