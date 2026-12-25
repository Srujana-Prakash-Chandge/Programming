# Accept one number and prints All Even Number till that Number


CheckEven = lambda No: (No % 2 == 0)

    
def main():
    print("Enter the number: ")
    Num = int(input())

    FData = list(filter(CheckEven, range(1, Num + 1)))
    
    
    print("Even Numbers: ", FData)
    


if __name__ == "__main__":
    main()