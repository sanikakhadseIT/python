from Arithmetic import *

def main():
     print(__name__)
     n=int(input("Enter a Number:"))
     p=int(input("Enter 2nd a Number:"))

     Ans=Add(n,p)
     print(Ans)

     Ans=Sub(n,p)
     print(Ans)

     Ans=Mul(n,p)
     print(Ans)

     Ans=Div(n,p)
     print(Ans)



if __name__=="__main__":
     main()