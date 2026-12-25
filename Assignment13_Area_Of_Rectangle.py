def AreaOfRectangle(Length, Width):

    Area = Length * Width
    print("Area of rectangle :", Area)

def main():
    
    Length = float(input("Enter length : "))
    Width = float(input("Enter width : "))

    AreaOfRectangle(Length, Width)

if __name__ == "__main__":
    main()
