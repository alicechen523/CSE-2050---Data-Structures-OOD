
def contains_permutation(input_string, pattern):
    """Returns True if input contains a substring that is a permutaiton of pattern"""
    
    #Checks if pattern is shorter than input_string
    if len(input_string) < len(pattern):
        return False
    
    #sets up dictionaries to count the letters in
    pattern_count = {}
    input_count = {}

    for char in pattern:
        #updates the char-count pair; increments by 1 if char appears again, default of count = 0 if char is not seen
        pattern_count[char] = pattern_count.get(char, 0) + 1
    
    for char in input_string[:len(pattern)]: #goes the length of pattern
        #same thing for input_string; counts the occurance for each letter
        input_count[char] = input_count.get(char, 0) + 1

    #goes through the rest of input_string
    for i in range(len(input_string) - len(pattern)):
        if input_count == pattern_count:
            return True #returns True if the occurance for each letter is the same for each interval of letters
    
        #shifts interval of letters over and counts letter occurances again
        if input_count[input_string[i]] == 1:
            del input_count[input_string[i]]
        else:
            input_count[input_string[i]] -= 1
            
        input_count[input_string[i + len(pattern)]] = input_count.get(input_string[i + len(pattern)], 0) + 1

    return input_count == pattern_count