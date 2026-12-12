a=abs(int(input()))
count = 0
if a==0:
  print("1")
else:
  while a >0:
    a=a//10
    count+=1
  print(count)
