temp=int(input())
n=temp
if n>=100000 and n<=999999:
    count=0
    while n>0:
        d=n%10
        count+=d
        n=n//10
    if count %3==0:
        first=temp//100000
        last=temp%10
        if first!=last:
            even=0
            n=temp
            while n>0:
                
                d=n%10
                if d%2==0:
                    even+=1
                n=n//10
            if even>=2:
                    print("valid")
            else:
                        print("not")
        else:
            print("not")        
    else:
        print("not")            
else:
    print("not")
        
        
