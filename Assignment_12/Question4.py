def DisplayNumbers(no):
    for i in range(1, no + 1):
        print(i, end=" ")

def main():
    print("Enter number:")
    no = int(input())
    DisplayNumbers(no)

if __name__ == "__main__":
    main()