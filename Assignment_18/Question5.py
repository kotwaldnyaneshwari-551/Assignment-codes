import MarvellousNum

def ListPrime(Values):
    Sum = 0

    for X in Values:
        if MarvellousNum.ChkPrime(X) == True:
            Sum = Sum + X

    return Sum

def main():
    data = []

    size = int(input("enter Number of Elements:"))

    print("Please enter the elements:")

    for i in range(size):
        No = int(input())
        data.append(No)

    Ret = ListPrime(data)
    print("Addition pof prime Number is:",Ret)

if __name__ == "__main__":
    main()