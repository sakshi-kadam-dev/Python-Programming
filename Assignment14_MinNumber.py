def MinNumber(No1, No2):
    
    if(No1<No2):
        return No1

    elif(No1==No2):
        return "Both numbers are equal"

    else:
        return No2

def main():

    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    
    print("Minimum numbers is : ", MinNumber(No1, No2))

if __name__ == "__main__":
    main()