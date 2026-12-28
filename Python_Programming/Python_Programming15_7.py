#Write a lambda function using filter() which accepts a list of Strings
#and returns list of Strings having length greater than 5

updatedstr = lambda a: len(a) == 5 

def main():
    Size = int(input("Enter the size of elements: "))
    
    Data = []
    print("Enter your String Elements: ")
    for i in range(Size):
        Value = str(input("Enter: "))
        Data.append(Value)

    Result = list(filter(updatedstr, Data))

    print("Original List: ", Data)
    print("List items with length 5: ", Result)

if __name__ == "__main__":
    main()