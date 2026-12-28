'''def Even(No):
   if No%2==0:
      return No
   else:
      return None

def main():
  Data=[]
  n=int(input("Enter how may elements you want to Add:"))
  for i in range(n):
     p=int(input("Enter a Element"))
     Data.append(p)
  print(Data)
  Fdata=list(filter(Even,Data))
  print(Fdata)

if __name__=="__main__":
   main()'''

Even=lambda No: No%2==0

def main():
  Data=[]
  n=int(input("Enter how may elements you want to Add:"))
  for i in range(n):
     p=int(input("Enter a Element"))
     Data.append(p)
  print(Data)
  Fdata=list(filter(Even,Data))
  print(Fdata)

if __name__=="__main__":
   main()