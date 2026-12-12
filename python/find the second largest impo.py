n=abs(int(input()))
maxi=sec=-1
if n==0 :
  print("-1")
else :
    while n > 0 :
     d = n % 10
     if d > maxi :
        sec = maxi
        maxi = d
     elif d < maxi and d > sec :
        sec = d
     n=n//10
    print(sec)
   
    
    
    
    
    
