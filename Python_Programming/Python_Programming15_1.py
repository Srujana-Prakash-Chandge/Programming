#Write a lambda function using map() which accepts a list of numbers
#and returns a list of squares of each numbers

SquaresNum = lambda a : a * a

def main():
    Size = int(input("Enter Number of Elements: "))
    Data = []

    print("Enter your Numbers: ")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Result = list(map(SquaresNum, Data))

    print("Original List: ", Data)
    print("Squared List: ", Result)


if __name__ == "__main__":
    main()

