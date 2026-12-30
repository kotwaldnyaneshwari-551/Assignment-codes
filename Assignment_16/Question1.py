import Arithmetic as Ar

def main():
    No1 = int(input("enter first number:"))
    No2 = int(input("enter second number:"))
    print("Addition is:",Ar.Add(No1,No2))
    print("Subtraction is:",Ar.Sub(No1,No2))
    print("Multiplication is:",Ar.Mult(No1,No2))
    print("Division is:",Ar.Div(No1,No2))

if __name__ == "__main__":
    main()