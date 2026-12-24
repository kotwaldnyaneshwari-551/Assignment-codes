def MulTable(num):
    for i in range(1,11,1):
        print(num*i, end=" ")

def main():
    no = int(input("Enter a number:"))
    MulTable(no)

if __name__ == "__main__":
    main()