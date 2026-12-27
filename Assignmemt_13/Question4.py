def BinaryEquivalent(no):
    return bin(no)[2:]

def main():
    print("Enter number:")
    no = int(input())
    print(BinaryEquivalent(no))

if __name__ == "__main__":
    main()