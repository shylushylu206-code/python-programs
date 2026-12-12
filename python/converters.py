s = input()
res = ""

for ch in s:
    asciii = ord(ch)

    if asciii >= 97 and asciii <= 122:
        asciii -= 32
        res += chr(asciii)

    elif asciii >= 65 and asciii <= 90:
        asciii += 32
        res += chr(asciii)

    else:
        res += ch

print(res)
