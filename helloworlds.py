a,b,c = "this", "my", "test"
print(a)
print(b)
print(c)


colour_set = {"black", "green"}
print("Original:", colour_set)

colour_set.add("Purple")
colour_set.discard("green")
print("Edited:", colour_set)
#Add and disregard a colur to set

int_list = [1,2,3,4,5]
print(int_list[0])
print(int_list[1])
print(int_list[2])

fuel = 15
if fuel > 20:
    print("Drive Fast")
elif fuel > 10:
    print("drive slow")
else:
    print("stop")


username = ("Enter username.")
password = ("Enter password")
if (username == "student") and (password == "noroff"):
    print ("logged in")
else:
    print("username or password invalid")


department = ("enter department")
if (department == "IT") or (department == "Networking"):
    print("You have access, welcome")
else: print("department invalid")


