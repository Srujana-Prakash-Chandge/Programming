# Accept one number and prints reverse of that number

def Reverse(Value):
    Reverse = 0
    
    while Value > 0:
        iDigit = int(Value % 10)
        Reverse = (Reverse * 10) + iDigit
        Value = int(Value / 10)
        
    
    return Reverse


def main():
    print("Enter the number: ")
    Num = int(input())
    Ans = Reverse(Num)
    print(Ans)


if __name__ == "__main__":
    main()