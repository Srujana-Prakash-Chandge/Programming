#accepts a number and prints that many number starting from 1

def Numbers(Value):
    NumberList = []
    for i in range(Value , 0, -1):
        NumberList.append(i)
    return NumberList    

def main():
    Num1 = int(input("Enter your Number: "))

    Ans = Numbers(Num1)
    print(Ans)

if __name__ == "__main__":
    main()