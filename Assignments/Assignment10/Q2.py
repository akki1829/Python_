def Summation(no):
   Sum=0
   for i in range(1,no+1):
        Sum=Sum+i
   return Sum
def main():
    value=int(input("Enter the number:"))
    Ans=Summation(value)
    print("Sum of natural numbers:",Ans)

if __name__=="__main__":
   main()