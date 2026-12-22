def Divisable():
    No = int(input("Enter the number : "))

    if(No%3 == 0 and  No%5 == 0):
        print(No,"This number is divisible by 3 & 5 ")

    else:
        print(No,"This number is not divisible by 3 & 5 ")
    
if __name__ == "__main__":
    Divisable()