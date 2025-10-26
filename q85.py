#If up to 0-100 units, you have to charge 1 dollar per unit. If 101-200 units, they have to charge 2 dollars per unit.
# If you use more than 200 units, you have to pay 3 dollars per unit


def calculate_cost(units):
    if units <= 100:
        cost = units * 1
    elif units <= 200:
        cost = 100 + (units - 100) * 2
    else:
        cost = 100 + 200 + (units - 200) * 3

    return cost

units =  eval(input("Enter the no of units: "))
cost = calculate_cost(units)

print(f"Total units used: {units} units")
print(f"Total cost: ${cost}")