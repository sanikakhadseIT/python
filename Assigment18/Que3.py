def Min(li):
   #return max(li)
   S=li[0]
   for i in li:
      if i<S:
         S=i
   return S

def main():
 n=int(input("Enter how many elements you wnat to Add:"))
 list=[]

 for i in range(n):
       p=int(input("Enter how many elements you wnat to Add:"))
       list.append(p)
 print(list)
 Ans=Min(list)
 print(Ans)

if __name__=="__main__":
  main()