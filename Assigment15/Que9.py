def Evenc(No):
   
    return No%2==0
 

def main():
  Data=[]
  n=int(input("Enter how may elements you want to Add:"))
  for i in range(n):
     p=int(input("Enter a Element"))
     Data.append(p)
  print(Data)
  Fdata=list(filter(Evenc,Data))
  print(Fdata)
  print(len(Fdata))

if __name__=="__main__":
   main()