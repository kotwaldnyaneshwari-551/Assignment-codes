def ReverseNumber(No):
    Rev = 0
    while No > 0:
        Dig = No % 10
        Rev = (Rev * 10) + Dig
        No = No // 10
    return Rev

def main():
    No = int(input("Enter a number:"))
    print(ReverseNumber(No))

if __name__ == "__main__":
    main()