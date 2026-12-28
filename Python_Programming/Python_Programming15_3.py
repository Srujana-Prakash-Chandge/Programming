#Write a lambda function using filter() which accepts a list of numbers
#and returns a list of odd numbers

OddNum = lambda a : a % 2 != 0  #sending true to Result if a is odd and viceversa

def main():
    Size = int(input("Enter Number of Elements: "))

    Data = []

    print("Enter your Numbers: ")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Result = list(filter(OddNum, Data))  #If number is odd its true and its added to the list and if false its getting filtered out

    print("Original List: ", Data)
    print("List of Only Odd Numbers: ", Result)

if __name__ == "__main__":
    main()
