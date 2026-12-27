from functools import reduce

Maximum_no = lambda no1,no2: no1 if no1 > no2 else no2

def main():
    Data = [19,34,5,8,99]

    print("Input Data:",Data)


    RData =reduce(Maximum_no, Data)

    print("Maximum element is:",RData)

if __name__ == "__main__":
    main()