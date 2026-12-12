n=abs(int(input()))
if n<=2:
  a=n*30
  print("Parking Fee: Rs.",a)
elif n<=5:
  a = (2 * 30) + (n - 2) * 50
  print("Parking Fee: Rs.",a)
else:
  a = (2 * 30) + (3 * 50) + (n - 5) * 40
  print("Parking Fee: Rs.",a)
    
