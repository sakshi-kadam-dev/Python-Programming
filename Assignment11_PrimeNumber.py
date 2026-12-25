def main():
    No = int(input("Enter the number : "))

    for i in range(2,No):
        if(No % i == 0 ):
            print("Not Prime number ")

    else:
        print("Prime number ")

if __name__ == "__main__":
    main()