def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # Check if s is a string
    if not isinstance(s, str):
        print("-1")
        return -1
    # Construct the reversed string: 
    # When looping through the string from left to right, 
    # we take each character and add it to the front of the string we’re building.
    # That way, the string slowly builds up backwards.
    reversed_s = ""
    for char in s:
        reversed_s = char + reversed_s  # put each char at the front
    print (reversed_s)    
    return reversed_s

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
string_reverse("Hello World")
string_reverse("Python")
