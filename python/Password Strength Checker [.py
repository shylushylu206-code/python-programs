pas=str(input())
if len(pas)>=8:
    upper=0
    lower=0
    digit=0
    special=0
    for ch in pas:
        if ch>='A' and ch<='Z':
            upper+=1
        if ch>='a' and ch<='z':
            lower+=1
        if ch>= '0' and ch<= '9':
            digit+=1
        if ch == '@' or ch == '#' or ch == '$' or ch == '!':
            special += 1
    if len(pas)>=8 and upper >= 1 and lower >= 1 and digit >= 1 and special >= 1:
             print("Strong Password")
    else:
         print("Weak Password")
else:
    print("Weak Password")
