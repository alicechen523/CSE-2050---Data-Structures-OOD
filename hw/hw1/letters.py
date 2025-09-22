import string

def count_letters(file):
    """Counts the number of times letters appears in a text file"""
    """Returns the dictionary of letter:count pairs"""
    
    # opening and reading file
    with open(file, "r") as f:
        text = f.read().lower()
    
    # defines alpahbet letters that are standard ascii lowercase chars
    # defines letters_count as the dictionary
    alphabet = string.ascii_lowercase
    letters_count = {}

    # if char is in alphabet and is in the dictionary already, then it will increment count
    # if not, then it creates a letter:count pair in the dictionary
    count = 0
    for char in text:
        if char in alphabet:
            if char in letters_count:
                letters_count[char] += 1
            else:
                letters_count[char] = 1
    
    f.close()
    return letters_count
    






