#A car starts from a stoplight and is traveling with a velocity of 10 m/sec east in 20 seconds.
# Write a program to find the acceleration of the car. [acc = (Vfinal−Vinitial)/Time].

initial_velocity=eval(input("Enter the initial velocity "))
#initial velocity=0
final_velocity=eval(input("Enter the final velocity "))
#final velocity=10
time=eval(input("Enter the time"))
#time=20

acc=(final_velocity-initial_velocity)/time 

print("acc",(acc))
