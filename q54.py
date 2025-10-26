#. find the ASCII value of character and character to ASCII

char = input("Enter a character: ")
ascii_value = ord(char)

print("The ASCII value of char is: ",ascii_value)

ascii_value = int(input("Enter an ASCII value (integer): "))
character = chr(ascii_value)

print("The character with ASCII value ascii_value is:  ", character)