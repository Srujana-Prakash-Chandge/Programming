# Accept one number and print multiplication table of that number


def Multiplication(Value):
    for i in range(1, 11, 1):
        No = Value * i
        print(No)

def main():
    print("Enter the number: ")
    Num = int(input())

    Result = Multiplication(Num)


if __name__ == "__main__":
    main()