#Write a lambda function using reduce() which accepts a list of numbers
#and returns addition of all numbers in the list
from functools import reduce

Addition = lambda a, b : a+b  #All the Numbers in the list will be assigned to a and b one by one and addition will be performed

def main():
    Size = int(input("Enter the number of elements: "))
    Data = []

    print("Enter your Numbers: ")
    for i in range(Size):
        Value = int(input("Enter: "))
        Data.append(Value)

    Result = int(reduce(Addition, Data))

    print("Original List: ", Data)
    print("Addition of all Numbers in List: ",Result )

if __name__ == "__main__":
    main()