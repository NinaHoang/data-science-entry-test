def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    
    # Check if dct is a dictionary
    if not isinstance(dct, dict):
        print("-1")
        return -1
    
    # If key exists, print the original value
    if key in dct:
        print(dct[key])
        # Update or add the key-value pair
        dct[key] = value
    
    # Print the updated dictionary
    print(dct)
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
update_dictionary({}, "name", "Alice")
update_dictionary({"age": 25}, "age", 26)
