#WAP TO READ AN INPUT AND CHECK FOR PALINDROME
# Program to check if the entered string or number is a palindrome

text = input("Enter a string or number: ")

# Convert to lowercase to make comparison case-insensitive
text = text.lower()

# Check if it reads the same backward
if text == text[::-1]:
    print("Palindrome ✅")
else:
    print("Not a palindrome ❌")
