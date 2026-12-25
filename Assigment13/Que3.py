n=int(input("Enter a Number:"))
Sum=0
for i in range(1,n):
    if n%i==0:
        Sum=Sum+i
if Sum==n:
    print("Perfect")
else:
    print("Not perfect")