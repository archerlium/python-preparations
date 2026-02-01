import os
temp_file = open("tempfile.txt","x")
temp_file.close()

if os.path.isfile("tempfile.txt"):
    print("file found, removing it...")
    os.remove(tempfile.txt)