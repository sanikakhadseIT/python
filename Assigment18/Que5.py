def Max(li):
    S=1
    Sum=0
    for i in range(2,li[s]):
       if li[i]%i!=0:
          Sum=Sum+li[i]
          s=s+1
    return Sum
    

   
def main():
 n=int(input("Enter how many elements you wnat to Add:"))
 list=[]

 for i in range(n):
       p=int(input("Enter elements to list:"))
       list.append(p)
 print(list)
 Ans=Max(list)
 print(Ans)

if __name__=="__main__":
  main()