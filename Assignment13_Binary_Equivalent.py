def Binary(No):
    if No == 0:
        print(0)
        return

    Binary = ""
    while No > 0:
        Remainder = No % 2
        Binary = str(Remainder) + Binary
        No = No // 2

    print("Binary equivalent :", Binary)

def main():
    
    No = int(input("Enter the number : "))
    Binary(No)

if __name__ == "__main__":
    main()
