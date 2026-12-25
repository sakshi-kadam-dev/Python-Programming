def AreaOfCircle(Radius,PI = 3.14):
    
    Area = PI * Radius * Radius
    print("Area of circle :", Area)

def main():
    
    Radius = float(input("Enter radius : "))
    AreaOfCircle(Radius)

if __name__ == "__main__":
    main()
