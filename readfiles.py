my_file = open("thefile.txt", "r")


for line in my_file:
    print(line,end="")
my_file.close()