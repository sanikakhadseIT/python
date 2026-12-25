n=int(input("Enter a No:"))
c=0
while n>0:
  a=n%10
  n=n//10
  c=c+a
print(c)