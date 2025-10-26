#Sum of even upto n natural no

n = int(input("Enter a natural number (n): "))
even_sum = 0

for i in range(2, n + 1, 2):
    even_sum += i

print("Sum of even numbers up to", n, "is", even_sum)


