#Suppose you want to develop a program to play a lottery. The program randomly generates a two-digit number, prompts the user to enter a two-digit number, and determines whether the user wins according to the following rules:
#	If the user’s input matches the lottery in the exact order, the award is $10,000.
#	If all the digits in the user’s input match all the digits in the lottery number, the award is $3,000.
#If one digit in the user’s input matches a digit in the lottery number, the award is $1,000.

import random

# Generate a random two-digit lottery number
lottery = random.randint(10, 99)

# Prompt the user to enter a two-digit number
user = int(input("Enter your two-digit lottery number: "))

print("Lottery number is:", lottery)

# Convert both numbers to strings for digit comparison
lottery_str = str(lottery)
user_str = str(user)

if user == lottery:
    print("Exact match! You win $10,000 🎉")
elif sorted(user_str) == sorted(lottery_str):
    print("Match all digits! You win $3,000 🥳")
elif (user_str[0] in lottery_str) or (user_str[1] in lottery_str):
    print("Match one digit! You win $1,000 😊")
else:
    print("Sorry, no match. Better luck next time!")
