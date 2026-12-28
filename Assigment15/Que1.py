'''def Square(No):
  return No*No

def main():
  Data=[]
  n=int(input("Enter how may elements you want to Add:"))
  for i in range(n):
     p=int(input("Enter a Element"))
     Data.append(p)
  print(Data)
  Rdata=list(map(Square,Data))
  print(Rdata)

if __name__=="__main__":
   main()'''

Square= lambda No: No*No

def main():
  Data=[]
  n=int(input("Enter how may elements you want to Add:"))
  for i in range(n):
     p=int(input("Enter a Element"))
     Data.append(p)
  print(Data)
  Rdata=list(map(Square,Data))
  print(Rdata)

if __name__=="__main__":
   main()