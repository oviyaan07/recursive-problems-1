def checkpower(n):
    if n<=0:
        return False
    if n==1:
        return True
    if n%4==0:
        return checkpower(n/4)
    return False
n=int(input("enter a number"))
if checkpower(n):
    print(f"{n} is a power of 4")
else:
    print(f"{n} is not a power of 4")