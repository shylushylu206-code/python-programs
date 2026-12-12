a=int(input())
if a <= 100:
  b=a*2
  print(f"Electricity Bill:Rs.{b}")
elif a >= 101 and a <= 200:
  b = (100 * 2) + (a - 100) * 3
  print(f"Electricity Bill:Rs.{b}")
elif a >= 201 and a <= 300:
  b = (100 * 2) + (100 * 3) + (a - 200) * 5
  print(f"Electricity Bill:Rs.{b}")
else :
  b = (100 * 2) + (100 * 3) + (100 * 5) + (a - 300) * 7
  print(f"Electricity Bill:Rs.{b}")
 
 
 
