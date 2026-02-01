
world = ["d","l","r","o","w"]
hello = "hello "

def reverse_word(world, hello):
    '''Function will join letters in "world" variable into a string,
    reverse "world" variable and capitalize the first letter and finally capitalize first letter in "hello" variable.
    '''
    world_str = ''.join(world)
    world_capitalized = world_str[::-1].capitalize()
    hello_capitalized = hello.capitalize()
    
    '''Create 2 outputs seperated by lines'''
    output1 = f"{hello_capitalized} {world_capitalized}"  # 'Hello World'
    output2 = f"{world_capitalized.upper()} {hello_capitalized.upper()}"  # 'WORLD HELLO'

    line = ('-' * 50)
    return output1, line, output2  # Return the two outputs

# Print Hello World outputs
helloworld = reverse_word(world, hello)
for result in helloworld:
    print(result)  