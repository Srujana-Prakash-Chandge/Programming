#print Factors

Addition = lambda a, b : a+b

Sub = lambda a, b : a-b

Div = lambda a, b : a / b

Multi = lambda a,b : a * b

def main():
    Num1 = int(input("Enter your Number: "))
    Num2 = int(input("Enter your Number: "))

    Ans = Addition(Num1, Num2)
    print("Addition: ", Ans)

    Ans = Sub(Num1, Num2)
    print("Substraction: ", Ans)

    Ans = Div(Num1, Num2)
    print("Division: ", Ans)

    Ans = Multi(Num1, Num2)
    print("Multiplication: ", Ans)
    
if __name__ == "__main__":
    main()