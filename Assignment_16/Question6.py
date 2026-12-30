def DisplayPattern(No):
    for i in range ( No ,0, -1):
        print(" * " * i)

def main():
    No = int(input("Enter a one number:"))
    DisplayPattern(No)

if __name__ == "__main__":
    main()