    #.Printing s.c.boss (1st letter of name and print full surname)
# Program to print initials of first and middle names and full surname

name = input("Enter full name: ").strip()
words = name.split()

# If there's more than one word
if len(words) > 1:
    initials = ".".join([w[0].upper() for w in words[:-1]])  # first letters except last
    surname = words[-1].capitalize()  # full last name
    print("Result:", initials + "." + surname)
else:
    # If only one word is entered (no surname)
    print("Result:", words[0].capitalize())
