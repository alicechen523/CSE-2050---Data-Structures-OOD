import string

def count_letters(text):
    alphabet = string.ascii_lowercase
    text = text.lower()
    letters_count = {}

    count = 0
    for char in text:
        if char in alphabet:
            if char in letters_count:
                letters_count[char] += 1
            else:
                letters_count[char] = 1
    return letters_count

text = "Alice Chen"
print(count_letters(text))