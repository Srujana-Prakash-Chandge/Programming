#Check Palindrome

def ChkPalindrome(Value):
    Reverse = 0
    Value2 = Value
    iDigit = 0

    while Value>0 :
        iDigit = int(Value % 10)
        Reverse = (Reverse * 10) + iDigit
        Value = int(Value / 10)

    if(Value2 == Reverse):
        return True
    else:
        return False

def main():
    Num = int(input("Enter your Number: "))
    Ans = ChkPalindrome(Num)

    if Ans== True:
        print("A Palindrome")
    else:
        print("Not a Palindrome")
    
if __name__ == "__main__":
    main()