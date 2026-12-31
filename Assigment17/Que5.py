n=int(input("Enter a Number:"))
for i in range(1,n):
    if n%2==0:
        print("Not prime")
        break
else:
    print("prime")