def Marks(no):
   if no>=75:
       print("Distinction")

   elif no>=60:
        print("First class")

   elif no>=50:
        print("Second Class")

   else:
       print("Fail")
       
def main():
    n=int(input("Enter a Marks:"))
    Marks(n)
    

if __name__=="__main__":
  main()