'''def Str(list):  
    return len(list)>5
    
def main():
    n=int(input("Enter how much no of string that you want to add:"))
    Data=[]
    for i in range(1,n+1):
        p=input(f"Enter a {i} string ")
        Data.append(p)
    print(Data)
    
    Fdata=list(filter(Str,Data))
    print(Fdata)
    

if __name__=="__main__":
    main()'''

Str=lambda list: len(list)>5
    
def main():
    n=int(input("Enter how much no of string that you want to add:"))
    Data=[]
    for i in range(1,n+1):
        p=input(f"Enter a {i} string ")
        Data.append(p)
    print(Data)
    
    Fdata=list(filter(Str,Data))
    print(Fdata)
    

if __name__=="__main__":
    main()