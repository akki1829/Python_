def Square(No):
    result=0
    result= No*No*No
    return result
def main():
    value= int(input("Enter the number:"))
    Ans =Square(value)
    print("Cube root is:",Ans)

if __name__=="__main__":
    main()