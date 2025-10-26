#wap to print sum of even no. up to 100

n=eval(input("enter n"))
sum=0

for x in range(1,n+1):
    if(x % 2==0):
        sum=sum+x
        print("Sum of even number is ",sum)