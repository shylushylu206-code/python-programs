n=input()
old=input()
new=input()
result=""
for ch in n:
  if ch==old:
    result=result+new
  else:
     result += ch
print(result)
