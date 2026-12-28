#Write a lambda function using filter() which accepts a list of Numbers
#and returns count of even numbers

from functools import reduce

evennum = lambda a : a % 2 == 0

def main():
    Size = int(input("Enter Number of Elements: "))
    Data = []

    print("Enter Your Numbers : ")
    for i in range(Size):
        value = int(input("Enter: "))
        Data.append(value)

    Result = list(filter(evennum, Data))

    print("Original List: ", Data)
    print("List of Even Numbers: ", Result)
    print("Count of Even Numbers: ", len(Result))

if __name__ == "__main__":
    main()