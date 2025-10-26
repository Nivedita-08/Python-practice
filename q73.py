#reverse the number, eg:2345 output=5432

n = eval(input("Enter the number : "))
reversed_number =0
while n>0:
    digit=n%10
    reversed_number= reversed_number*10+digit
    n=n//10
print("reversed_number:",reversed_number)   