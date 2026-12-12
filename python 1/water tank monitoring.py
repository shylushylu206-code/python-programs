n=abs(int(input()))
a=(n/100)*100
if a==0:
  print("Empty Tank")
elif a<=25:
  print("Low Water")
elif a<=75:
  print("Medium Water")
elif a<=99:
  print("High Water")
else:
  print("Tank Full")
