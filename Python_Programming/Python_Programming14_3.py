#Write a lambda function which accepts two numbers
#and returns maximum number

MaximumNo = lambda num1, num2 : num1 if num1 > num2 else num2

def main():
    Value1 = int(input("Enter Number1: "))
    Value2 = int(input("Enter Number2: "))


    print("Maximum number is : ", MaximumNo(Value1, Value2))

if __name__ == "__main__":
    main()