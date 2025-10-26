# iv.All in one(74.i to 74.iii)
def count_vowels(text):
    vowels = 'aeiouAEIOU'
    vowel_count = sum(1 for char in text if char in vowels)
    return vowel_count

def count_words_and_spaces(text):
    words = text.split()
    word_count = len(words)
    space_count = text.count(" ")
    return word_count, space_count

def count_characters(text):
    character_count = len(text)
    return character_count

def count_all(text):
    vowel_count = count_vowels(text)
    word_count, space_count = count_words_and_spaces(text)
    character_count = count_characters(text)
    return vowel_count, word_count, space_count, character_count

text = "hello , i am nivedita "

vowel_count, word_count, space_count, character_count = count_all(text)

print("iv. All in one:", vowel_count, word_count, space_count, character_count)