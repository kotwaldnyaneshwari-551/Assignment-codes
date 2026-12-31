def Add(No1,No2):
    return  No1 + No2 


def main():
    No1 = int(input("Enter First Number:"))
    No2 = int(input("Enter Second Number:"))
    Ans = Add(No1,No2)   
    print("Addition is:", Ans)

if __name__ == "__main__":
    main()