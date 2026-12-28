#Write a lambda function using filter() which accepts a list of numbers
#and returns a list of even numbers

EvenNum = lambda a : a % 2 == 0  #sending true to Result if a is even and viceversa

def main():
    Size = int(input("Enter Number of Elements: "))

    Data = []

    print("Enter your Numbers: ")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Result = list(filter(EvenNum, Data))  #If number is even its true and its added to the list and if false its getting filtered out

    print("Original List: ", Data)
    print("List of Only Even Numbers: ", Result)

if __name__ == "__main__":
    main()
