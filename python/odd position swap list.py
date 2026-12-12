
s = int(input())
l = list(map(int, input().split()))

for i in range(0, s, 2):
    for j in range(i+1, i+2):
        if j < s:
            l[i], l[j] = l[j], l[i]

print(*l)
