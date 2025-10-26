#. WAP to test whether the given sides will form a triangle or not

side1 = eval(input("Enter length of side1: "))
side2 = eval(input("Enter length of side2: "))
side3 = eval(input("Enter length of side3: "))    
    
if (side1 + side2 > side3) and (side1 + side3 > side2)and (side2 + side3 > side1):
     print("Yes, these sides can form a triangle.")
else:
      print("No, these sides cannot form a triangle.")



