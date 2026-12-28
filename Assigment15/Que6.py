'''from functools import reduce

def Minimum(A,B): 
    if A<B:
        return A
    else:
        return B
    
def main():
    Data=[]
    n=int(input("How many Elements you want to Add:"))
    for i in range(n):
        p=int(input("Enter a Element:"))
        Data.append(p)
    print(Data)

    RData=reduce(Minimum,Data)
    print(RData)

if __name__=="__main__":
    main()'''

from functools import reduce

Minimum=lambda A,B: A if A<B else B
    
def main():
    Data=[]
    n=int(input("How many Elements you want to Add:"))
    for i in range(n):
        p=int(input("Enter a Element:"))
        Data.append(p)
    print(Data)

    RData=reduce(Minimum,Data)
    print(RData)

if __name__=="__main__":
    main()