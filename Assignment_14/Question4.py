from functools import reduce

Adddition = lambda A,B : A + B

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data",Data)


    RData =reduce(Adddition, Data)

    print("Data after reduce:",RData)

if __name__ == "__main__":
    main()