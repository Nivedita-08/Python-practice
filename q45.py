#. wap to print sum of odd no.s from 1 to 100

n=eval(input("enter n"))
sum=0

for x in range(1,n+1):
    if(x % 2 == 1):
        sum=sum+x
print("Sum of odd number is ",sum)