#Write a lambda function which accepts one number
#and returns True if the Number is Even otherwise false

EvenNum = lambda No : True if No % 2 == 0 else False

def main():
    Value = int(input("Enter your Number: "))

    print(EvenNum(Value))

if __name__ == "__main__":
    main()