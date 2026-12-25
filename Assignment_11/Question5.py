def CheckPalindrome(No):
    Rev = 0
    Temp = No
    while Temp > 0:
        Dig = Temp % 10
        Rev = (Rev * 10) + Dig
        Temp = Temp // 10
    if Rev == No:
        return True
    else:
        return False

def main():
    No = int(input("Enter a number:"))
    if CheckPalindrome(No):
        print("Number is palindrome")
    else:
        print("Number is not palindrome")

if __name__ == "__main__":
    main()