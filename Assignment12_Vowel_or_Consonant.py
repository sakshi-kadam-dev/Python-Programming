def ChkVowel(Ch):
    if Ch.lower() in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    Ch = input("Enter a character : ")
    ChkVowel(Ch)

if __name__ == "__main__":
    main()
