#WAP in python for finding the area of the triangle if its all the three sides are given (different sides)

import math

a = eval(input("Enter the length of the first side: "))
b = eval(input("Enter the length of the second side: "))
c = eval(input("Enter the length of the third side: "))

s = (a + b + c) / 2

area = math.sqrt(s * (s - a) * (s - b) * (s - c))**0.5

print("The area of the triangle is: ",area)