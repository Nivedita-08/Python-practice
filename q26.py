#. we have to raise a sponsorship amount to rs50000.if two groups has raised Rs 5200 and 6800 respectively. 
# Now we have to divide the residual amount among five groups that have still to raise the amount

total_amount = 50000

group1 = 5200
group2 = 6800

remaining_amount = total_amount - (group1 + group2)

remaining_groups = 5

amount_per_group = remaining_amount / remaining_groups

print("Each of the remaining groups needs to raise :  ",amount_per_group)