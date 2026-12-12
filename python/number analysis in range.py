a,b=map(int,input().split())
count3=0
count5=0
total=0

for i in range(a,b+1):
    if i%3==0 and i%5==0:
        print(i,end="")
        total=total+i
    elif i%5==0 :
        count3+=1
    elif i%3==0  :
        count5+=1
print()
print(count3)
print(count5)
print(total)
