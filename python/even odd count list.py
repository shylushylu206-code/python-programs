s=int(input())
li=list(map(int,input().split()))
even=0
odd=0
for i in range ( 0 ,len(li)):
  if li[i]%2==0:
    even+=1
  else:
    odd+=1
print(even,end=" ")
print(odd,end="")
