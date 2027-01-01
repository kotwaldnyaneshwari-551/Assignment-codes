def Minimum(Values):
    Min = Values[0]

    for X in Values:
        if X > Min:
            Min = X

    print("Maximum is:",Min)

def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Minimum(data)

if __name__ == "__main__":
    main()