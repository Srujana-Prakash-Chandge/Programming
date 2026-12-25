# Accept one number a print cube of that number
def ChkDivisiblity(Value):
    if(Value % 3 == 0 and Value % 5 == 0):
        return True
    else:
        return False

def main():
    print("Enter the number: ")
    Num = int(input())

    Result = ChkDivisiblity(Num)

    if(Result == True):
        print("It is Divisible by 3 & 5")
    else:
        print("It is not Divisible by 3 & 5")

if __name__ == "__main__":
    main()