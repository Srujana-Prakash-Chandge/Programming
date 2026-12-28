#Write a lambda function using reduce() which accepts a list of numbers
#and returns maximum number

from functools import reduce

MaxNum = lambda a,b: a if a > b else b #All the Numbers in the list will be assigned to a and b one by one & compared one by one then max value will be sent to Result 

def main():
    Size = int(input("Enter the size of elements: "))
    Data = []

    print("Enter your Numbers: ")
    for i in range(Size):
        Value = int(input("Enter: "))
        Data.append(Value)

    Result = reduce(MaxNum, Data)

    print("Original List: ", Data)
    print("Max Element from List: ", Result)

if __name__ == "__main__":
    main()