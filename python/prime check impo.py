num=int(input())
if num<=1:
  print("Not Prime Number")
else:
  
  count=0
  for i in range(1,num+1):
     if num%i==0:
         count+=1
  print("Prime Number" if count==2 else "Not Prime Number")
  
#  for i in range(1,(num//2)+1):
# print("Prime Number" if count==0 else "Not Prime Number")

num=int(input())
if num<=1:
  print("Not Prime Number")
else:
  
    for i in range(1,(num//2)+1):
     if num%i==0:
         print("Not Prime Number")
         break
    else:
      print("Prime Number")
  
