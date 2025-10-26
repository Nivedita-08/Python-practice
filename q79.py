#printing all prime number in range(1-20)

for n in range(1,28):
    count=0
    i=1
    while(i<=n):
        if(n%i==0):
            count=count+1
        i=i+1
    if(count==2):
        print(n, end=" ")
        
