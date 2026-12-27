
CheckDivisible = lambda No: (No % 3 == 0 and No % 5 == 0)

def main():
    Data = [1,3,6,7,8,15,30]
    print("Input Data Is:",Data)

    FData = list(filter(CheckDivisible,Data))
    print("Numbers Divisible by 3 and 5:",FData)

if __name__ == "__main__":
    main()