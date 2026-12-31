n=int(input("Enter a Number:"))
for i in range(n):
    for j in range(5-i,0,-1):
        print("*",end="")
    print()