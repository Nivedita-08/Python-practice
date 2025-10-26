#a/2 +a/3+a/4+………….a/(n-1)

a = eval(input("Enter the number: ")) 
n = eval(input("Enter the number: "))
sum_series = 0

for i in range(2, n):
    sum_series += a / i

print("Sum of the series:", sum_series)