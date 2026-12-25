def Reverse(No):
    Total = 0

    while No > 0:
        Total = Total * 10 + No % 10
        No = No // 10

    return Total

def main():
    No = int(input("Enter the number : "))

    Ans = Reverse(No)

    print(Ans)

if __name__ == "__main__":
    main()