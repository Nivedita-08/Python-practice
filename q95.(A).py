#Finding the no of 
# i.vowels

def is_vowel(char):
    vowels = 'aeiouAEIOU'
    return char in vowels

character = 'j'
if is_vowel(character):
    print(f"{character} is a vowel")
else:
    print(f"{character} is not a vowel")