s = input()
dic = {}

for i in s:
    if i != " ":
        if i not in dic:
            dic[i] = 1
        else:
            dic[i] += 1

for i in dic:
    print(i, dic[i])
