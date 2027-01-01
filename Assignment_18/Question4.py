def Frequency(Values , Search):
    Count = 0

    for X in Values:
        if X == Search:
            Count = Count + 1
    
    return Count

def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Search = int(input("Enter Elements to search:"))

    Ret = Frequency(data, Search)
    print("Frequency is:",Ret)
    
if __name__ == "__main__":
    main()