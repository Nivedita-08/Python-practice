#Sum of odd upto n natural no

n = int(input("Enter a natural number (n): "))
odd_sum = 0

for i in range(1, n + 1, 2):
    odd_sum += i

print("Sum of odd numbers up to", n, "is", odd_sum)