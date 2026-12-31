n=int(input("Enter a Number:"))
Sum=0
while n!=0:
    a=n%10
    n=n//10
    Sum=Sum+a
print(Sum)
