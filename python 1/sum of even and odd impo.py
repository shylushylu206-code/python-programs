a=abs(int(input()))
even=0
odd=0
while a > 0 :
  d= a % 10
  if (d % 2==0) :
    even=even+d
  else :
    odd=odd+d
  a=a//10
print(f"Sum of even digits={even}")
print(f"Sum of odd digits={odd}")
  
  
   
