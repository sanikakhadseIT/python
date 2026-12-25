n=int(input("Enter a Number:"))
temp=n
rev=0
while n>0:
    a=n%10
    n=n//10
    rev=rev*10+a
if rev==temp:
    print("palindrome")
else:
    print("not Palindrome")
