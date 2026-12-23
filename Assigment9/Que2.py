def chkgreater(no1,no2):
    if no1>no2:
        return no1
    else:
        return no2


def main():
    V1=int(input("Enter Number 1st:"))
    V2=int(input("Enter Number 2nd:"))

    Ans=chkgreater(V1,V2)
    print(f"{Ans} is Gratest")


if __name__=="__main__":
    main()