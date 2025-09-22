def is_anagram(word1, word2):
    """Returns True if word1 is an anagram of word2"""
    max = 0
    for x in word1:
        if char(x) > char(x+1):
            max = x