def Addition(Values):
    Sum = 0

    for X in Values:
        Sum = Sum + X

    print("Addition is:",Sum)

def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Addition(data)

if __name__ == "__main__":
    main()