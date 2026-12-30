def Sum_Digit(No):
    Ans = 0
    for Digit in str(abs(No)):
        Ans = Ans + int(Digit)
    return Ans
    

def main():
    No = int(input("Enter a number:"))
    Ret = Sum_Digit(No)
    print("Addition of all numbers:",Ret)

if __name__ == "__main__":
    main()