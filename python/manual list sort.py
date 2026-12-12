s=int(input())
l=list(map(int,input().split()))
for i in range(0,s):
  for j in range(0,s-i-1):
    if l[j]>l[j+1]:
      l[j],l[j+1]=l[j+1],l[j]
print(*l)
