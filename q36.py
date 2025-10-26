#. Program to Prompt for a Score between 0.0 and 1.0. If the Score Is Out of Range, Print an Error. 
# If the Score Is between 0.0 and 1.0,Print a Grade – >=.9=A; >=0.8=B; >=0.7=C; >=0.6=D; <0.6=E



# Program to prompt for a score between 0.0 and 1.0
score = float(input("Enter a score between 0.0 and 1.0: "))

if score < 0.0 or score > 1.0:
    print("Error: Score out of range!")
else:
    if score >= 0.9:
        grade = "A"
    elif score >= 0.8:
        grade = "B"
    elif score >= 0.7:
        grade = "C"
    elif score >= 0.6:
        grade = "D"
    else:
        grade = "E"
    
    print("Grade:", grade)
