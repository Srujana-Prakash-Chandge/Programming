# Accept one number and prints All Even Number till that Number

def CheckPrime(Value):

    for i in range(2, Value):
        if Value % i == 0:
            return True
        else:
            return False

def main():
    print("Enter the number: ")
    Num = int(input())
    Ans = CheckPrime(Num)

    if(Ans == True):
        print("It is not prime")
    else:
        print("Its  prime")


if __name__ == "__main__":
    main()