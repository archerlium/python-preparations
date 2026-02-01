my_file = open("thefile.txt", "w")
write_me = "these lines\nWill be written \ninto the file"

my_file.write(write_me)
my_file.write("extra line 1")
my_file.close()