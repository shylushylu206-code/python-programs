n=input()
upper=0
lower=0
digit=0
special=0
for ch in n:
      if ch>='A' and ch<='Z':
        upper+=1
      elif ch>='a' and ch<='z':
        lower+=1
      elif ch>='0' and ch<='9':
        digit+=1
      else:
        special+=1
print(upper)
print(lower)
print(digit)
print(special)
