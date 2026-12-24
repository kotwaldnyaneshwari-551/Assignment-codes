def Cube(Number):
    return Number*Number*Number
def main():
    Number = int(input("Enter a Number:"))
    Result = Cube(Number)
    print(Result)

if __name__ == "__main__":
    main()