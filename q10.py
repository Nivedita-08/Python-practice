#Surface area of a prism can be calculated if the lengths of the three sides are known. 
#Write a program that takes the sides as input (read it as integer) and prints the surface area of the prism (Surface Area = 2ab + 2bc + 2ca)

a=eval(input("Enter the value of a"))
b=eval(input("Enter the value of b"))
c=eval(input("Enter the value of c"))

area=(2*a*b)+(2*b*c)+(2*c*a)
print("area of prism",(area))
