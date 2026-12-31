def Check(No):
    if No>0:
        return "possitive"
    elif No<0:
        return "Negative" 
    else:
        return "Zero"
    
def main():
  n=int(input("Enter a Number"))
  Ans=Check(n)
  print(Ans)
    
    
    
if __name__=="__main__":
    main()