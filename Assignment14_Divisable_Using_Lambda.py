Divisible = lambda X : X % 5 == 0

def main():

    No = int(input("Enter the number: "))

    if Divisible(No):
        print("The number is divisible by 5")
    else:
        print("The number is not divisible by 5")

if __name__ == "__main__":
    main()