number = 100

count = 0
max_count = 10  

while count < max_count:
    if number % 2 == 0:
        cube = number ** 3
        print(f"The cube of {number} is {cube}")
        count += 1  
    number += 1  