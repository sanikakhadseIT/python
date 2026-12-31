def Max(li):
   #return max(li)
   l=li[0]
   for i in li:
      if i>l:
         l=i
   return l

def main():
 n=int(input("Enter how many elements you wnat to Add:"))
 list=[]

 for i in range(n):
       p=int(input("Enter how many elements you wnat to Add:"))
       list.append(p)
 print(list)
 Ans=Max(list)
 print(Ans)

if __name__=="__main__":
  main()