#WAP to check whether the given sides will form a right angle triangle or not


side1 = eval(input("Enter length of side1: "))
side2 = eval(input("Enter length of side2: "))
side3 = eval(input("Enter length of side3: "))    

if side1 == 90 or side2== 90 or side3 == 90:
     print("the triangle is a Right Triangle")
else:
      print("No, the triangle is not a Right Triangle")
