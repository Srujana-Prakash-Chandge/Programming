#Check Vowel or Consonent

def ChkVowel(Value):
    if Value == 'a' or Value == 'e' or Value == 'i' or Value == 'o' or Value == 'u' or Value == 'A'or Value == 'E'or Value == 'I'or Value == 'O'or Value == 'U':
        return True
    else:
        return False

def main():
    Num = str(input("Enter your Number: "))
    Ans = ChkVowel(Num)

    if Ans == True:
        print("A Vowel")
    else:
        print("A Consonent")
    
if __name__ == "__main__":
    main()