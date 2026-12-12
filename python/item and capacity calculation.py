items = int(input())
capacity = int(input())
ans= items//capacity
if items%capacity!=0:
  ans+=1
#boxes = (items + capacity - 1)//capacity
print(ans)
