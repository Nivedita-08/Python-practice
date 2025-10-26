# '''There is a clothing discount, if amount is less than 2000, the discount percent is 5% 
# when the cost is between 2001-5000, the discount price is 25% 
# if the cost is 5001-10000, the discount is 35%. 
# if the cost is more than 10000, the discount is 50%'''

def calculate_discount(cost):
    if cost < 2000:
        discount_percent = 5
    elif 2000 <= cost <= 5000:
        discount_percent = 25
    elif 5001 <= cost <= 10000:
        discount_percent = 35
    else:
        discount_percent = 50

    discount = (discount_percent / 100) * cost
    return discount

cost = eval(input("Enter the cost: "))
discount = calculate_discount(cost)
final_cost = cost - discount

print(f"Total cost: ${cost}")
print(f"Discount: ${discount}")
print(f"Final cost after discount: ${final_cost}")