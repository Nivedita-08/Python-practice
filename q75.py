#reverse all the number from 100 to 1 eg:001,99,89….

n=int(input("Enter a number:"))
i=1
print("Factors of", n, "are:")
while i<=n:
    if n%i==0:
        print(i)
    i=i+1