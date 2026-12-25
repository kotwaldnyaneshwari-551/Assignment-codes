def ChkVowel(ch):
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("not vowel")

def main():
    print("Enter character:")
    ch = input()
    ChkVowel(ch)

if __name__ == "__main__":
    main()