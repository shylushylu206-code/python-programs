n=input()

upper=0
digit=0
special=0
for i in n:  
        if i>="A" and i<="Z":
            upper+=1
        elif i>="0 "and i<="9":
            digit+=1
        elif not(i>="a" and i<="z"):
            special+=1
print()
if len(n)>=8 and upper>=1 and digit>=1 and special>=1:
                print("valid")
else:
                print("invalid")
