def DivNum(No):
    if No % 5 == 0:
        print("True")
    else:
        print("False")

def main():
    No = int(input("Enter a number:"))
    DivNum(No)

if __name__ == "__main__":
    main()