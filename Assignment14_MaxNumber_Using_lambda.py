MaxNumber = lambda No1, No2: No1 if No1 > No2 else No2

def main():

    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    
    print("Maximum numbers is : ", MaxNumber(No1, No2))

if __name__ == "__main__":
    main()