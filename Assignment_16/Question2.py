def DisplayPattern(No):
    for i in range(No):
        print(" * " *  No)
    

def main():
    No = int(input("enter a number:"))
    DisplayPattern(No)

if __name__ == "__main__":
    main()