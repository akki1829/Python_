Square = lambda No: No*No

def main():
    Numbers = []

    Size = int(input("Enter Number of Elements : "))

    for i in range(Size):
        No = int(input("Enter a number : "))
        Numbers.append(No)

    Result = list(map(Square,Numbers))
    print("Square Root is :",Result)

if __name__ == "__main__":
    main()