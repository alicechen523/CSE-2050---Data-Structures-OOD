
def remove_characters(input_string, to_remove):
    """Returns input but without the characters in remove"""
    to_remove_set = set(to_remove) #turns the string remove into a set
    output = []

    for char in input_string:
        if char not in to_remove_set: #checks if the current char is in the set of letters to remove
            output.append(char)
    
    return "".join(output) #list output -> string output

