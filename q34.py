#Take the angles from the user of a triangle and state whether its types(acute, obtuse or right)
side1 = eval(input("Enter length of side1: "))
side2 = eval(input("Enter length of side2: "))
side3 = eval(input("Enter length of side3: "))    
    
if side1 == 90 or side2== 90 or side3 == 90:
     print("the triangle is a Right Triangle")
     
elif side1 < 90 and side2 < 90 and side3 < 90:
        print("the triangle is a Acute Triangle")
else:
      print("the triangle is a Obtuse Triangle")  
    
