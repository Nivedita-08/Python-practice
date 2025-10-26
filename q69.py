#cube of even number, beginning from 100-1

n=100
while n>=1:
    if n%2==0:
        cube=n*n*n
        print("The cube of",n,"is:",cube)
    n=n+1