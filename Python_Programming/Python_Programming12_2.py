#print Factors

def Factors(Value):
    factorss=[]
    for i in range(1, Value + 1):
        if (Value % i == 0):
            factorss.append(i)
    return factorss

def main():
    Num = int(input("Enter your Number: "))
    Ans = Factors(Num)

    print("Factors: ", Ans)
    
if __name__ == "__main__":
    main()