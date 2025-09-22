def is_anagram(word1, word2):
    """Compares 2 strings and returns a boolean denoting whether they are anagrams"""

    """Sorted alphabetically; if they match, then returns True"""
    check = True
    if sorted(word1) == sorted(word2):
        return(check)
    else:
        check = False
        return(check)