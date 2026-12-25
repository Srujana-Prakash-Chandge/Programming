#accept marks and display grade

def main():
    Num1 = int(input("Enter your Number: "))

    if(Num1>= 75):
        print("Distinction")
    elif(Num1 >=60):
        print("First Class")
    elif(Num1 >=50):
        print("Second Class")
    elif(Num1 < 50):
        print("Fail")

if __name__ == "__main__":
    main()