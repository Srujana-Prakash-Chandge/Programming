#Write a lambda function which accepts one number
#and returns True if the Number is Divisible by 5

DivBy5 = lambda Num : True if Num % 5 == 0 else False 

def main():
    Value = int(input("Enter your Number: "))

    print(DivBy5(Value)) 

if __name__ == "__main__":
    main()