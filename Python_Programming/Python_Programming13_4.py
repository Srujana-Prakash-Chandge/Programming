#accept one number print its binary equivalent

def BinaryEqui(Value):
    Binary = ""

    while Value > 0:
        Rem = Value % 2
        Binary = str(Rem) + Binary
        Value = Value // 2

    return Binary

def main():
    Num1 = int(input("Enter your Number: "))

    Result = BinaryEqui(Num1)

    print("Binary Equivalent is:", Result)

if __name__ == "__main__":
    main()
