x = int(input())
y = int(input())
if x < 12:
    dis = y * 0.5
    final = y - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
    
elif x <= 25:
    dis = y * 0.2
    final = y - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
    
elif x <= 59:
    dis = 0
    final = y - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
    
else: 
    dis = y * 0.3
    final = y - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
