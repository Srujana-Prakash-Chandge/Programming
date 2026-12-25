# Accept one number and prints Count of Digits in that Number

def CheckPrime(Value):
    iDigit = 0
    Count = 0

    while Value > 0:
        iDigit = int(Value % 10)
        Count = Count + 1
        Value = int(Value / 10)

    return Count

def main():
    print("Enter the number: ")
    Num = int(input())
    Ans = CheckPrime(Num)
    print(Ans)


if __name__ == "__main__":
    main()