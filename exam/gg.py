# Named function to add two numbers together
def add_named(a, b):
    return a + b

# Inline lambda function for the same output
add_inline = lambda a, b: a + b

a = 10
b = 15

# Print named function
named_function = add_named(a, b)
print(f"named function output: {named_function}")

# Print inline function
inline_function = add_inline(a, b)
print(f"inline function output: {inline_function}")
