from functools import reduce

Product_No = lambda no1,no2: no1*no2

def main():
    Data = [1,2,3,4]

    print("Input Data:",Data)


    RData =reduce(Product_No, Data)

    print("Product Of all elements:",RData)

if __name__ == "__main__":
    main()