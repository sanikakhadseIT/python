def Area(no1,PI=3.14):
   Area=no1*no1*PI
   return Area
def main():
    n=int(input("Enter a Radius:"))
    ans=Area(n)
    print(ans)

if __name__=="__main__":
  main()