def SumDigits(No):
    Total = 0

    while No > 0:
        Total = Total + No % 10
        No = No // 10

    return Total

def main():
    No = int(input("Enter the number : "))

    Sum = SumDigits(No)

    print(Sum)

if __name__ == "__main__":
    main()