my_file2 = open("thefile.txt", "a")

for i in range(0, 2):
    my_file2.write("new line{}\n".format(i + 1))  # Corrected the syntax for write()

my_file2.close()
