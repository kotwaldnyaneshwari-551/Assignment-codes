def Maximum(Values):
    Max = Values[0]

    for X in Values:
        if X > Max:
            Max = X

    print("Maximum is:",Max)

def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Maximum(data)

if __name__ == "__main__":
    main()