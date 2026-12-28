Add=lambda x,y,z:x if x>y and x>z else y if y>z else z
n=int(input("Enter a Number"))
p=int(input("Enter a Number"))
s=int(input("Enter a Number"))
ans=Add(n,p,s)
print(ans,'is Greatest')