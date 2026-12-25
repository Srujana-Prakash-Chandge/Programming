# Check which number is greater
def ChkGreater(value1, value2):
    if (value1 > value2):
        return True
    else:
        return False

def main():
    No1 = int(input("Enter Number1 : "))
    No2 = int(input("Enter Number2 : "))

    Check = ChkGreater(No1, No2)

    if(Check == True):
        print("Number 1 is greater")
    else:
        print("Number 2 is greater")

if __name__ == "__main__":
    main()