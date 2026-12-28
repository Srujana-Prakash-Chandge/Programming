#Write a lambda function using reduce() which accepts a list of Numbers
#and returns product of all Numbers

from functools import reduce

product = lambda a,b : a*b

def main():
    Size = int(input("Enter Number of Elements: "))
    Data = []

    print("Enter Your Numbers : ")
    for i in range(Size):
        value = int(input("Enter: "))
        Data.append(value)

    Result = (reduce(product, Data))

    print("Original List: ", Data)
    print("Product of all Numbers: ", Result)

if __name__ == "__main__":
    main()