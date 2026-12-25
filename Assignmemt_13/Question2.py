def AreaCircle(radius):
    PI = 3.14
    return PI * radius * radius

def main():
    print("Enter radius:")
    radius = float(input())
    print("Area of circle:", AreaCircle(radius))

if __name__ == "__main__":
    main()