#. find the total percentage of a student if he had appeared for 3 test and the weightage was like:a-30%,b-30% and final-40% and
# he scored 412,423 and 430 respectively out of 500 for each one.Find the overall percentage the student scored out of 500

a_score = 412
b_score = 423
final_score = 430

max_score = 500

a_weightage = 0.30
b_weightage = 0.30
final_weightage = 0.40

weighted_average = (
    a_score * a_weightage +
    b_score * b_weightage +
    final_score * final_weightage
)

overall_percentage = (weighted_average / (a_weightage + b_weightage + final_weightage)) * max_score

print("The overall percentage out of 500 is: ",overall_percentage)