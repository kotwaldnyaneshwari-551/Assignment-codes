def CountDigit(No):
    return len(str(abs(No))) # abs means absolute valuve example: print(abs(-5)) will return 5

def main():
    No = int(input("Enter a number:"))
    print(CountDigit(No))
if __name__ == "__main__":
    main()