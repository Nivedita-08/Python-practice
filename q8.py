#A plane travels 395,000 meters in 9000 seconds. Write a program to find the speed of the plane (Speed = Distance / Time)

distance = eval(input("Enter the distance traveled in meters: "))
#distance=395000
time = eval(input("Enter the time taken in seconds: "))
#time=9000

speed = distance / time
print("The speed of the plane is ",(speed))
