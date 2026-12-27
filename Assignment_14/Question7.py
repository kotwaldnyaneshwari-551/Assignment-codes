Greater_5 = lambda Word :  len(Word) > 5 

def main():
    Data = ["Python","Java","C++", "JavaScript"]

    print("Input Data:", Data)
    
    FData = list(filter(Greater_5,Data))
    print("Words having Greater than 5:",FData)

if __name__ == "__main__":
    main()