#Write a lambda function which accepts one number
#and returns True if the Number is Odd otherwise false

OddNum = lambda Num : True if Num % 2 != 0 else False

def main():
    Value = int(input("Enter your Number: "))

    print(OddNum(Value))

if __name__ == "__main__":
    main()