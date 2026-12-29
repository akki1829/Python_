Even = lambda No : No % 2 == 0

def main():
    Number = []

    Size = int(input("Enetr a Number of Elements You Want : "))

    for i in range(Size):
        No = int(input("Enter a Number : "))
        Number.append(No)

    Ans = len(list(filter(Even,Number)))
    print("Total Count of Even Number is : ",Ans)

if __name__ == "__main__":
    main()