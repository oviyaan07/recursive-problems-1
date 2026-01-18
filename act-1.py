def reversenum(num):
    if num>0:
        last=num%10
        num=num//10
        if num>0:
            currnum=reversenum(num)
            return last*pow(10,len(str(currnum)))+currnum
    return last
num=int(input("enter a number"))
r=reversenum(num)
print(f"the reverse of {num} is {r}")