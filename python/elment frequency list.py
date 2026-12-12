   
s = int(input())
l = list(map(int, input().split()))

l1 = []

for i in range(0, len(l)):
    if l[i] not in l1:
        c = 0
        for j in range(0, len(l)):
            if l[i] == l[j]:
                c += 1

        l1.append(l[i])
        print(f"{l[i]} - {c} times")
