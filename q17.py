#WAP TO COMPUTE THE TAX AMT TO BE PAID ON RS 12,23,423,if the tax % is 15 and the income up to RS 3,00,000 is tax free

def tax(income, rate, free_limit):
    income = income - free_limit
    amount =    income * (rate / 100)
    return amount

income = 12,23,423  
rate = 15    
free_limit = 3,00,00  

tax_to_be_paid = tax(income, rate, free_limit)

print("Tax amount to be paid: Rs ",tax_to_be_paid)