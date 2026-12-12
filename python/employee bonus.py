
sal = float(input())
years = int(input())
if years > 10:
      bonus = sal * 0.2
       
       
elif years >= 6:
      bonus = sal * 0.15
       
       
elif years >= 3:
      bonus = sal * 0.1
       
       
else:
      bonus = sal * 0.05
      
final = sal + bonus
       
print(f"Bonus: Rs. {bonus}")
print(f"Final Salary: Rs. {final}")
