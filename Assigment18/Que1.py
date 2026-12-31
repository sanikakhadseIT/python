def Add(li):
   Sum=0
   for i in li:
      Sum=Sum+i
   return Sum



def main():

 
 n=int(input("Enter how many elements you wnat to Add:"))
 list=[]

 for i in range(n):
       p=int(input("Enter how many elements you wnat to Add:"))
       list.append(p)
 print(list)
 Ans=Add(list)
 print(Ans)

    
 
if __name__=="__main__":
  main()