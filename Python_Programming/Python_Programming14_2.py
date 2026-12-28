#Write a lambda function which accepts one number
#and returns cube of that number

cube = lambda No : No ** 3

def main():
    print("Enter your Number: ")
    Value = int(input())

    print("Cube of your Number is : ", cube(Value))

if __name__ == "__main__":
    main()