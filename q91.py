#(a+1)/2 +(a+3)/4 + (a+5)/6+………….n terms
# Program to find the sum of the series:
# (a+1)/2 + (a+3)/4 + (a+5)/6 + ... up to n terms

a = float(input("Enter the value of a: "))
n = int(input("Enter the number of terms: "))

sum_series = 0
num = a + 1   # starting numerator
den = 2       # starting denominator

for i in range(1, n + 1):
    sum_series += num / den
    num += 2   # numerator increases by 2 each term
    den += 2   # denominator increases by 2 each term

print("Sum of the series =", round(sum_series, 2))
