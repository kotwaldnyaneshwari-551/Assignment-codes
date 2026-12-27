Largest = lambda A,B,C : A if A > B and A > C else B if B  > C else C

def main():
    print("Largest Number:",Largest(10,20,30))

if __name__ == "__main__":
    main()