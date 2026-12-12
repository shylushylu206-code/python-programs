=abs(int(input()))
if n==0:
  print("0")
else:
  s=9
while n>0:
  d=n%10
  if d<s:
    s=d
  n=n//10  
print(s)
