def CheckPrime(No):
    if No <= 1:
        return False
    for i in range(2,No):
        if No % i == 0:
            return False
    return True

def main():
    No = int(input("Enter a number:"))
    Ret = CheckPrime(No)
    if Ret == True:
        print("It is prime number")
    else:
        print("It is not prime number")
    
if __name__ == "__main__":
    main()