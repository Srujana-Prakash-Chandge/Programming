def main():
    Num1 = int(input("Enter Length of Rectangle: "))
    Num2 = int(input("Enter Width of Rectangle: "))

    area = lambda length, width : length * width

    print("Arera of Rectangle is: ", area(Num1, Num2))
    
if __name__ == "__main__":
    main()