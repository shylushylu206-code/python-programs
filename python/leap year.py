x = int(input())
x > 0
if( x % 400 == 0):
  print("Leap Year")
elif( x % 4 == 0 and x % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
