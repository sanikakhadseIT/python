def CheckSum(No):
    if No%2==0:
        return True
    else:
        return False

def main():
    n=int(input("Enter a Number"))
    Ans=CheckSum(n)
    if Ans==True:
        print(n,"is positive")
    else:
        print(n,"is Negative")
    

if __name__=="__main__":
    main()