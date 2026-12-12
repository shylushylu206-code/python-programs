def prime(n) :
  count=0
  for i in range(1,n+1):
    if n % i == 0 :
      count+=1
      
  if count==2:
    return True
  else :
    return False
    

def reverse(n):
  rev=0
  while n>0 :
    last=n%10
    rev = rev * 10 + last 
    n=n//10
  return rev
n = int(input())
if prime(n) and prime(reverse(n)):
  print("YES")
else :
  print("NO")
