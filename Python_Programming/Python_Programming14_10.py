#Write a lambda function which accepts three numbers
#and returns the largest of all 3

LargestNum = lambda a,b,c : a if a>b and a>c else b if b>c else c

def main():
    Value1 = int(input("Enter your Number1: "))
    Value2 = int(input("Enter your Number2: "))
    Value3 = int(input("Enter your Number3: "))

    print("Largest Number is : ", LargestNum(Value1, Value2, Value3)) 

if __name__ == "__main__":
    main()