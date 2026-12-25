def ChkPerfect(no):
    total = 0
    for i in range(1, no):
        if no % i == 0:
            total = total + i
    return total == no

def main():
    print("Enter number:")
    no = int(input())
    if ChkPerfect(no):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()