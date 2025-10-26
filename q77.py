#fibonacci series

n= int(input("Enter the number of terms: "))
a=0
b=1
count=0
while count<n:
    print(a)
    a,b=b,a+b
    count=count+1