num=int(input())
if num>=1000 and num<=9999:
    a=num//1000
    b=(num//100)%10
    c=(num//10)%10
    d=num%10
    if not(a==b==c==d):
        
        if (a+b!=c+d):
            
            even=0
            odd=0
            if a%2==0:
                even+=1
            else:
                odd+=1
                
            if b%2==0:
                    even+=1
            else:
                    odd+=1
            if c%2==0:
                       even+=1
            else:
                        odd+=1
            if d%2==0:
                        even+=1
            else:
                        odd+=1
            if even>0 and odd>0:
                            print("pin")
            else:
                            print("weak")

        else:
            print("weak")    
    else:
        print("weak")    
else:
    print("weak")
