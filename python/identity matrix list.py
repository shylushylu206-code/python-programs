n = int(input())
li = []
for i in range(n):
    row = list(map(int, input().split()))
    li.append(row)
ind = True
for i in range(n):
    for j in range(n):
        if i == j:
            if li[i][j] != 1:
                ind = False
        else:
            if li[i][j] != 0:
                ind = False
if ind:
    print("Identity Matrix")
else:
    print("Not Identity Matrix")
