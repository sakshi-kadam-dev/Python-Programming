def Factorial():
    No = int(input("Enter the number : "))

    Sum = 1

    for i in range(1,No+1):

        Sum = Sum * i

    print(Sum)

if __name__ == "__main__":
    Factorial()