def SumDigit(No):
    Sum = 0
    while No > 0:
        Sum += No % 10
        No = No // 10
    return Sum

def main():
    No = int(input("Enter a number:"))
    print(SumDigit(No))

if __name__ == "__main__":
    main()