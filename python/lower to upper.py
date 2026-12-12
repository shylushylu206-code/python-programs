string=input()
res=""
for ch in string:
    asci=ord(ch)
    if asci>=97 and asci<=122:
        asci=asci-32
        res=res+chr(asci)
    else:
        res=res+ch
print(res)
