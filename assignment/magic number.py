n=abs(int(input()))
while n > 9:
    count =0
    while n>0:
        d=n%10
        count=count+d
        n=n//10
    n=count 
if n==1:
    print("magic")
else:
    print("not")
