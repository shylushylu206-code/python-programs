num=int(input())
emp=num
c=0
while num >0:
  
  num=num//10
  c+=1
   
  
num=emp
t=0
while num >0:
  d=num%10
  t=t+(d**c)
  num=num//10
print("Armstrong Number" if (emp==t) else "Not Armstrong Number")
