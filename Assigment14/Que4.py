'''Minimum=lambda x,y: x if x<y else y
n=int(input("Enter a Number:"))
p=int(input("Enter a Number:"))
ans=Minimum(n,p)
print(ans," is minimun number")'''

Minimum=lambda x,y:  x<y 
n=int(input("Enter a Number:"))
p=int(input("Enter a Number:"))
ans=Minimum(n,p)
if ans==True:
    print(n,"is Smallest")
else:
    print(p,"is Smallest")
