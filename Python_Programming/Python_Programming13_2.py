def main():
    Num1 = int(input("Enter Radius of Circle: "))
    PI = 3.14

    area = lambda R , PI: 2 * PI * R 

    print("Area of Circle is: ", area(Num1, PI))
    
if __name__ == "__main__":
    main()