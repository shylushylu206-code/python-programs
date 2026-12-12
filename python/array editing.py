
n = int(input())
li = list(map(int, input().split()))
opplist=list(input().split())
if opplist[0]=='D':
  index=int(opplist[1])
  li.pop(index)
elif opplist[0]=='U':
  index=int(opplist[1])
  val=int(opplist[2])
  li[index]=val
if len(li)==0:
  print("EMPTY")
else:
  print(*li)
 
