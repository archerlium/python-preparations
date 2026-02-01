print("opening thefile.txt")
myfile = open("thefile.txt")

print()
print("First methods and properties: ")
print("name: ", myfile.name)
print("mode: ",myfile.mode)
print("closed: ",myfile.closed)
print("readable: ",myfile.readable())
print("writable: ",myfile.writable())

print("closing file..")
myfile.close