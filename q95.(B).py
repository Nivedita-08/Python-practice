# ii.Words  and space

def count_words_and_spaces(text):
    words = text.split()
    word_count = len(words)
    space_count = text.count(" ")
    return word_count, space_count

text = "hello , i am nivedita "
word_count, space_count = count_words_and_spaces(text)
print("Words:", word_count)
print("Spaces:", space_count)