#1+ a + a^2 + a^3+……….a^10

a = eval(input("Enter the number: "))
n = eval(input("Enter the series: "))

series_sum = (1 - a**(n+1)) / (1 - a)

print("The sum of the geometric series is:", series_sum)