#Printing s.c.b (1st letter)
# Program to print the initials of a name
name = input("Enter full name: ")

# Split the name into words
words = name.split()

# Take the first letter of each word, capitalize it, and join with dots
initials = ".".join([word[0].upper() for word in words]) + "."

print("Initials:", initials)
