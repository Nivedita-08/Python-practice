#area of square  

def area(a):
    return a * a

a = eval(input("Enter the length of one side of the square: "))
square_area = area(a)
print("the area of the square : ",(square_area ))

#area of rectangle 

length = eval(input("Enter the length of the rectangle: "))
width = eval(input("Enter the width of the rectangle: "))

area = length * width
print("the area of the  rectangle : ",(area))

#area of circle(take pi=3.14)

pi = 3.14 

radius = eval(input("Enter the radius of the circle: "))
area = pi * (radius ** 2)
print("the area of the  circle : ",(area))