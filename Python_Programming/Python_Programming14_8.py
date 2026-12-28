#Write a lambda function which accepts two numbers
#and returns the Addition

Addition = lambda a,b : a+b

def main():
    Value1 = int(input("Enter your Number1: "))
    Value2 = int(input("Enter your Number2: "))

    print("Addition is : ", Addition(Value1, Value2)) 

if __name__ == "__main__":
    main()