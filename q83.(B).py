# b. based on number of side print the shape

def print_shape(num_sides):
    if num_sides == 3:
        print("Triangle")
    elif num_sides == 4:
        print("Quadrilateral")
    elif num_sides == 5:
        print("Pentagon")
    elif num_sides == 6:
        print("Hexagon")
    else:
        print("Unknown shape")

num_sides = eval(input("Enter the sides: "))
print_shape(num_sides)