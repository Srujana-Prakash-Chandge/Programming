# Accept one number and prints Sum of Count of Digits in that Number

def CheckPrime(Value):
    Sum = 0

    while Value > 0:
        Digit = Value % 10
        Sum = Sum + Digit
        Value = Value // 10

    return Sum


def main():
    print("Enter the number: ")
    Num = int(input())
    Ans = CheckPrime(Num)
    print(Ans)


if __name__ == "__main__":
    main()