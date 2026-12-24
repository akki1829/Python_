def Divsion(No):
    if(((No%3) == 0) and ((No%5) == 0)):
       return True
    else:
        return False

def main():
    value(int(input("enter the number:")))
    Ans=Divsion(value)
    if(Ans== True):
        print("Number is Divisible by 3 and 5")
    else:
        print("Number is not Divisible by 3 and 5")

if __name__=="__main__":
    main()
