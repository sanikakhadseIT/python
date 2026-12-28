'''def Div(No):
   if No%3==0 and No%5==0:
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
  Fdata=list(filter(Div,Data))
  print(Fdata)

if __name__=="__main__":
   main()'''

Div=lambda No: (No%3==0 and No%5==0)

def main():
  Data=[]
  n=int(input("Enter how may elements you want to Add:"))
  for i in range(n):
     p=int(input("Enter a Element"))
     Data.append(p)
  print(Data)
  Fdata=list(filter(Div,Data))
  print(Fdata)

if __name__=="__main__":
   main()