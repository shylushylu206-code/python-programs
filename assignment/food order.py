total=0
item=0
while True:
    n=int(input())
    if n==1:
        total+=120
        item+=1
    elif n==2:
        total+=250
        item+=1
    elif n==3:
        total+=100
        item+=1
    elif n==4:
        total+=80
        item+=1
    else:
        break
if total>500:
    discount=total*0.10
else:
    discount=0
final=total-discount
print(item)
print(total)
print(discount)
print(final)
