#Write a lambda function using filter() which accepts a list of Numbers
#and returns list of Numbers divisible by both 5 & 3

DivBy3and5 = lambda a: a % 3 == 0 and a % 5 == 0

def main():
    Size = int(input("Enter the size of elements: "))
    
    Data = []
    print("Enter your Numbers: ")
    for i in range(Size):
        Value= int(input("Enter: "))
        Data.append(Value)

    Result = list(filter(DivBy3and5, Data))

    print("Original List: ", Data)
    print("Numbers divisible by both 5 & 3: ", Result)

if __name__ == "__main__":
    main()