'''n=int(input("enter a no:"))
count=0
for i in range(2,n+1):
   if n%i==0:
      count+=1
if count==1:
   print("primt")
else:
   print("Not")'''



'''n=int(input("enter a no:"))
for i  in range(2,n+1):
    if n%i==0:
        print("Not Prime")
        break
else:
  print("prime")'''



prime=lambda x:  all(  x%i!=0 for i in range(2,x))
x=prime(6)
if x:
    print(" prime")
else:
    print(" not prime")




    

    