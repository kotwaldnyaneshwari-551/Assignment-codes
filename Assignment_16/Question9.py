def Count_Digit(No):
    return len(str(abs(No)))
    

def main():
    No = int(input("Enter a number:"))
    Ret = Count_Digit(No)
    print("number of digits:",Ret)

if __name__ == "__main__":
    main()