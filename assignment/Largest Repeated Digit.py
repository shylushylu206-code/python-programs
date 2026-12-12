n=abs(int(input()))
lar=-1
while n>0:
    d=n%10
    temp=n
    count=0
    while temp>0:
        r=temp%10
        if r==d:
            count+=1
        temp=temp//10
    if count>=2:
        if d> lar:
            lar=d
    n=n//10
print(lar)
