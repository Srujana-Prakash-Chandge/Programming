#Write a lambda function using reduce() which accepts a list of numbers
#and returns minimum number

from functools import reduce

MinNum = lambda a,b: a if a < b else b #All the Numbers in the list will be assigned to a and b one by one & compared one by one then max value will be sent to Result 

def main():
    Size = int(input("Enter the size of elements: "))
    Data = []

    print("Enter your Numbers: ")
    for i in range(Size):
        Value = int(input("Enter: "))
        Data.append(Value)

    Result = reduce(MinNum, Data)

    print("Original List: ", Data)
    print("Min Element from List: ", Result)

if __name__ == "__main__":
    main()