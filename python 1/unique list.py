n=int(input())
li=list(map(int,input().split()))
s=[]
for index in range(0,len(li)):
  if li[index] not in s:
    s.append(li[index])
print(*s)
