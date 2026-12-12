x=int(input())

if x > 10000:
  dis = x*0.20
  final=x-dis
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {final:.2f}")
elif x >= 5000 and x <= 10000:
  dis = x*0.10
  final=x-dis
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {final:.2f}")
elif x >= 2000 and x < 5000:
  dis = x*0.05
  final=x-dis
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {final:.2f}")
else:
  dis = 0
  final=x
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {final:.2f}")
 
