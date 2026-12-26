EvenNumber = lambda X : X % 2 == 0

def main():

    No = int(input("Enter the number: "))

    if EvenNumber(No):
        print("The number is even.")
        
    else:
        print("The number is odd.")

if __name__ == "__main__":
    main()