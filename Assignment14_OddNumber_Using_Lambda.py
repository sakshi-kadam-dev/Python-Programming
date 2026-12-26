OddNumber = lambda X : X % 2 != 0

def main():

    No = int(input("Enter the number: "))

    if OddNumber(No):
        print("The number is odd.")
        
    else:
        print("The number is not odd.")

if __name__ == "__main__":
    main()