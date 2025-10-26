#WAP to find the quotient and  remainder of a given number
#(Note: whenever we will take the input from the user we will change it to integer because by default its taking in the form of string, so use eval)

num = eval(input("Enter an integer: "))
divisor = eval(input("Enter another integer as the divisor: "))

quotient = num // divisor
print("The quotient of {num} divided by {divisor} is: ", quotient)

remainder = num % divisor
print("The remainder of {num} divided by {divisor} is: ", remainder)