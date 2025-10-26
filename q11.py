#. You need to empty out the rectangular swimming pool which is 12 meters long, 7 meters wide and 2 meter depth. You have a pump which can move 17 cubic meters of water in an hour.
# Write a program to find how long it will take to empty your pool? (Volume = l * w * h, and flow = volume/time).

length=eval(input("Enter the lenght of the pool "))
width=eval(input("Enter the width of the pool"))
height=eval(input("Enter the height of the pool"))
quantity=eval(input("Enter the quantity of water removed in an hour"))

volume=length*width*height
print("the volume of the pool is ",(volume))

time=eval(input("Enter the time "))
flow=volume/time
print("flow",(flow))

