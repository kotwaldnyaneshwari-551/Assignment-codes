Even_No = lambda No:No % 2 == 0 

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data:",Data)

    FData =len(list(filter(Even_No,Data)))
    print("Count of Even Number:",FData)

if __name__ == "__main__":
    main()