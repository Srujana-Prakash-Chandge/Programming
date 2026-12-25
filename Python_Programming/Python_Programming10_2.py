# Accept one number and print sum of first N Natural Numbers


def Summation(Value):
    No = 0
    for i in range(1, Value + 1):
        No = No + i
    return No
        

def main():
    print("Enter the number: ")
    Num = int(input())

    Result = Summation(Num)
    print(Result)


if __name__ == "__main__":
    main()