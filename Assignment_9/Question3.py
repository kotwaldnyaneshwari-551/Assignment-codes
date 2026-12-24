def Square(Number):
    return Number*Number
def main():
    Number = int(input("Enter a Number:"))
    Result = Square(Number)
    print(Result)

if __name__ == "__main__":
    main()