stdata={
    "id":[1,2,3,4,5],
    "Name":["sanket","hitesh","Nirav","Gopal","Darshan"],
    "city":["rajkot","baroda","surat","pune","Mumbai"]
}

# print(stdata)
# print(stdata["id"][0])

for i , j in stdata.items():
    print(i,j[0])