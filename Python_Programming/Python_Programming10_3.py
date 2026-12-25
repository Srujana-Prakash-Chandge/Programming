# Accept one number and print Factorial of that Number


def Factorial(Value):
    No = 1
    for i in range(1, Value + 1):
        No = No * i
    return No
        

def main():
    print("Enter the number: ")
    Num = int(input())

    Result = Factorial(Num)
    print(Result)


if __name__ == "__main__":
    main()