def Sum_Number(No):
    total = 0
    for i in range(1,No + 1):
        total = total + i
    return(total)
        

def main():
    N = int(input("Enter a number : "))
    result = Sum_Number(N)
    print("Sum :", result)
if __name__ == "__main__":
    main()