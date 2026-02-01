def reverse_word(world, hello):
    # Join the list to form the string "World"
    world_str = ''.join(world)  # This creates "dlrow"
    
    # Capitalize 'hello' and the final output for world
    hello_cap = hello.capitalize()  # Capitalizes to "Hello"
    world_cap = world_str[::-1].capitalize()  # Reverse to "World" and capitalize
    
    # Create formatted outputs
    output1 = f"{hello_cap} {world_cap}"  # "Hello World"
    output2 = f"{world_cap.upper()} {hello_cap.upper()}"  # "WORLD HELLO"
    
    return output1, output2  # Return the two outputs

# Given variables
world = ["d", "l", "r", "o", "w"]  # This spells "drow"
hello = "hello"  # The string "hello"

# Call the function and print the results
results = reverse_word(world, hello)  # Call the function with the arguments
for result in results:  # Loop through the results
    print(result)  # Print each result
