def Freq(li):
   s=int(input("enter freq elem"))
   return li.count(s)
   
   

def main():
 n=int(input("Enter how many elements you wnat to Add:"))
 list=[]

 for i in range(n):
       p=int(input("Enter how many elements you wnat to Add:"))
       list.append(p)
 print(list)
 Ans=Freq(list)
 print(Ans)

if __name__=="__main__":
  main()