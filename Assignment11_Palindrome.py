def Palindrome(No):
    Original = No
    Total = 0

    while No > 0:
        Total = Total * 10 + No % 10
        No = No // 10

    return Original == Total

def main():
    No = int(input("Enter the number : "))

    if Palindrome(No):
        print("Palindrome")
    else:
        print("Not palindrome")

if __name__ == "__main__":
    main()
