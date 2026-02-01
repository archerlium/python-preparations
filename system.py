import sys

print("python version: ", sys.version)
print("python interpretor: ", sys.executable)
print("Folders where python searches for models: "), 
for folder in sys.path:
    print(folder)

