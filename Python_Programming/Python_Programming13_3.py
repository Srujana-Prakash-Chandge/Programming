#check for Perfect Number

def PerfectNum(Value):
    total = 0
    for i in range(1, Value):
        if(Value % i == 0):
            total = total + i

    if(Value == total):
        return True
    else:
        return False

def main():
    Num1 = int(input("Enter your Number: "))
    
    Result = PerfectNum(Num1)

    if Result == True:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")
    
if __name__ == "__main__":
    main()