#Armstrong number

n=eval(input("Enter the number"))
sum=0
order=len(str(n))
temp=n
while(n>0):
    digit=n%10
    sum+=digit**order
    n=n/10
if(sum==temp):
    print("Armstrong")
else:
    print("Not an Armstrong ")