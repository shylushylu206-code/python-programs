n = float(input())

if n > 500000:
    rate = 8
elif n >= 200000:
    rate = 6
elif n >= 50000:
    rate = 4
else:
    rate = 2

interest = (n * rate) / 100
maturity = n + interest

print(f"Annual Interest: Rs. {interest:.2f}")
print(f"Maturity Amount: Rs. {maturity:.2f}")
