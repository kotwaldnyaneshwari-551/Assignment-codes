def AreaRectangle(length, width):
    return length * width

def main():
    print("Enter length and width:")
    length, width = map(float, input().split())
    print("Area of rectangle:", AreaRectangle(length, width))

if __name__ == "__main__":
    main()