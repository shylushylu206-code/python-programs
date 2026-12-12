floors = int(input())
start = int(input())
p = int(input())

weights = list(map(int, input().split()))

total = sum(weights)

print("Total Weight:", total, "kg")

if total > 500:
    print("Lift Status: Overloaded")
    print("Lift Movement: Not Allowed")

else:
    print("Lift Status: Approved")

    n = int(input())
    commands = input().split()

    floor = start
    invalid = ""

    for i in commands:

        if i == 'U':
            if floor < floors - 1:
                floor += 1
            else:
                invalid = "Invalid Movement: Maximum Floor Reached"

        elif i == 'D':
            if floor > 0:
                floor -= 1
            else:
                invalid = "Invalid Movement: Ground Floor Reached"

    if invalid != "":
        print(invalid)

    print("Final Floor:", floor)
