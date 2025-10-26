#WAP REVERSE EVERY WORD IN A SENTENCE
# Program to reverse every word in a sentence

sentence = input("Enter a sentence: ")

# Split sentence into words, reverse each word, then join back
reversed_words = " ".join([word[::-1] for word in sentence.split()])

print("Reversed words sentence:", reversed_words)
