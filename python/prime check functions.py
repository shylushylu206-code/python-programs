def prime(n) :
  count=0
  for i in range(1,n+1):
    if n % i == 0 :
      count+=1 
  if count==2:
    print("yes")

  else :
    print("no")
    
num1,num2=map(int,input().split())
prime(num1)
prime(num2)def prime(n) :
  count=0
  for i in range(1,n+1):
    if n % i == 0 :
      count+=1 
  if count==2:
    print("yes")

  else :
    print("no")
    
num1,num2=map(int,input().split())
prime(num1)
prime(num2)
