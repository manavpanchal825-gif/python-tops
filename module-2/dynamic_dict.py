stdata={}

n=int(input("Enter Number Of Pairs: "))

for i in range(n):
    key=input("Enter Key: ")
    value=input("Enter Value: ")
    stdata[key]=value

print(stdata)