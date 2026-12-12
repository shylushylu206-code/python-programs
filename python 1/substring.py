text=input()
pattern=input()
for index in range(len(text)):
  if text[index:index+len(pattern)]==pattern:
    print("YES")
    break
else:
  print("NO")
