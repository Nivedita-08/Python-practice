#check the number is palindrome or not eg:121- is palindrome

n=int(input("Enter a number: "))
original_number=n
reverse=0
while n>0:
    remainder=n%10
    reverse= reverse*10+remainder
    n=n//10
if original_number ==reverse:
    print("Number is pallindrome")
else:
    print("Number is not pallindrome")