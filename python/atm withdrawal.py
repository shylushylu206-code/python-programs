a=int(input())
w=int(input())

if w > 0:
  if(w%100==0):
    if w<=a:
       r=a-w
       if r>=1000:
          print(f"Remaining Balance: {r}")
       else:
          print("Minimum balance of Rs. 1000 must be maintained")
    else:
       print("Insufficient balance")
  else:
     print("Withdrawal amount must be a multiple of 100")
else:
     print("Invalid withdrawal amount")
