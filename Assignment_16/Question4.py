def Factors_Addition(No):
    Ans = 0
    for i in range(1, No ):
        if No % 2 == 0:
            Ans = Ans + i
    return Ans

def main():
    No = int(input("Enter a number:"))
    Ret = Factors_Addition(No)
    print("Addition of Factors:",Ret)

if __name__ == "__main__":
    main()