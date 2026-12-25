def Calculator(no1, no2):
    print("Addition:", no1 + no2)
    print("Subtraction:", no1 - no2)
    print("Multiplication:", no1 * no2)
    if no2 == 0:
        print("Division: Cannot divide by zero")
    else:
        print("Division:", no1 / no2)

def main():
    print("Enter two numbers:")
    no1, no2 = map(int, input().split())
    Calculator(no1, no2)

if __name__ == "__main__":
    main()