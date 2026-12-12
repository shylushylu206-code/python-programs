working = int(input())
present = int(input())
percent = (present/working) * 100


if percent >= 95:
  print(f"Attendance Percentage: {percent:.2f}%")
  print(f"Excellent Attendance")
elif percent >= 85:
  print(f"Attendance Percentage: {percent:.2f}%")
  print("Good Attendance")
elif percent >= 75:
  print(f"Attendance Percentage: {percent:.2f}%")
  print("Eligible for Examination")  
else:
  print(f"Attendance Percentage: {percent:.2f}%")
  print("Not Eligible")

