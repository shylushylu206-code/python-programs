size=int(input())
li=list(map(int,input().split()))
start=0
end=size-1
while(start < end):
  li[start],li[end]=li[end],li[start]
  start+=1
  end-=1
print(*li)
