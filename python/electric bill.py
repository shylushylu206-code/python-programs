bill=int(input())
if bill<=100:
  p=(bill*2)
elif bill<=200:
  p=((100*2)+(bill-100)*3)
elif bill<=300:
  p=((100*2)+(100*3)+(bill-200)*5)
else:
  p=((100*2)+(100*3)+(100*5)+(bill-300)*7)
  
print(f"Electricity Bill: Rs. {p}")


 
