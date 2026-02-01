import os

# Get the current working directory
current_dir = os.getcwd()

# List all items (files and directories) in the current directory
items = os.listdir(current_dir)

# Print the items
for item in items:
    print(item)
