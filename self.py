# a1=1
# b1=2
# a=a1+b1
# b=a1-b1
# a=a1-b1

# print("orginal: ",a1,b1)
# print("swapped: ",a,b)

# for i in range(20):
#     if i==14:
#         break 
#     if i%2==0:
#         continue
#     if i==9:
#         pass

#     print(i)

# def sum(a,b):
#     return a+b
# a=2
# b=3
# sum1=sum(a,b)
# print("sum is: ",sum1)

def sum(a,b):
    try:
        return a+b
    except:
        print("An error occurred")
    finally:
        print("Execution completed")

a='2'
b=3
sum1=sum(a,b)
print("sum is: ",sum1)