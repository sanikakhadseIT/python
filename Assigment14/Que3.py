'''Maximum=lambda x,y: x if x>y else y
n=int(input("Enter a Number:"))
p=int(input("Enter a Number:"))
ans=Maximum(n,p)
print(ans)'''

Maximum=lambda x,y:  x>y 
n=int(input("Enter a Number:"))
p=int(input("Enter a Number:"))
ans=Maximum(n,p)
if ans==True:
    print(n,"is greatest")
else:
    print(p,"is Greatest")
