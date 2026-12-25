def Area(no1,no2):
   Area=no1*no2
   return Area
def main():
    n=int(input("Enter a Number:"))
    p=int(input("Enter a Width:"))
    ans=Area(n,p)
    print(ans)

if __name__=="__main__":
  main()