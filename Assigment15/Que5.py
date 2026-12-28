from functools import reduce

def Maximum(A,B):
    return A+B

def main():
    n=int(input("Enter how many elements do you want to Add:"))
    Data=[]
    for i in range(n):
        p=int(input("Enter Element:"))
        Data.append(p)
    print(Data)

    Rdata=reduce(Maximum,Data)
    print(Rdata)

if __name__=="__main__":
    main()