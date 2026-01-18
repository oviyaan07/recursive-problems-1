def revstr(s):
    if len(s)==1:
        return s[0]
    firstchar=s[0]
    return revstr(s[1:])+firstchar
stri=input("enter a string:")
r=revstr(stri)
print(f"the reverse of {stri} is {r}")