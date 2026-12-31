def Div(No):
    if No%5==0:
        return True
    else:
        return False
    
def main():
    n=int(input("Enter a Number"))
    Ans=Div(n)
    print(Ans)
    
    
if __name__=="__main__":
    main()