#the standard form of quadratic equation is given by: ax^2+bx+c=0 where, d=b^2-4*a*c is known as discrimination which determine nature of the root of the equation:
# -if d>0, root are real and unequal
# - if d=0, root are real and equal
# -if d<0, root are imaginary 

def find_roots(a, b, c):
    discriminant = b**2 - 4 * a * c

    if discriminant > 0:
        return "Real and Unequal Roots"
    elif discriminant == 0:
        return "Real and Equal Roots"
    else:
        return "Imaginary Roots"


a = eval(input("Enter the firstnumber: ")) 
b = eval(input("Enter the second number: ")) 
c = eval(input("Enter the third number: ")) 

result = find_roots(a, b, c)
print("Nature of roots:", result)
