def getdata(id,name,subject):
    print("Student Id:",id)
    print("Student Name:",name)
    print("Student Subject:",subject)


n = int(input("Enter Number Of Students: "))
for i in range(n):
    stid=input("Enter Student Id: ")
    stname=input("Enter Student Name: ")
    stsub=input("Enter Student Subject: ")

getdata(stid,stname,stsub)