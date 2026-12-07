stdata=[]

n=int(input("Enter Number Of Students: "))

for i in range(n):
        sid=int(input("Enter Student Id: "))
        sname=input("Enter Student Name: ") 
        ssub=input("Enter Student Subject: ")
        
        
        st={ "id": sid, "name": sname, "subject": ssub }
        stdata.append(st)

# print(stdata)

for i in stdata:
        print(i)