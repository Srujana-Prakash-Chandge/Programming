#Write a lambda function which accepts one number
#and returns square of that number

square = lambda no: no*no

def main():
    Value = int(input("Enter your Number: "))

    print("The square of your Number is: ", square(Value))

if __name__ == "__main__":
    main()