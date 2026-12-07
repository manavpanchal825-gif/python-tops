"""a = {input("Enter a set of numbers: ")}
set = set{}
for i in range(int(a)):
    myset = int(input("Enter a number: "))
    set.add(myset)
print(set)"""


myset =set()

n= int(input("Enter the number of elements in the set: "))

for i in range(n):
    x=input("Enter a number: ")
    myset.add(x)
print(myset)
