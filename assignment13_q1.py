def Area(length, width):
    Area=length*width

    return Area

def main():
    a=float(input("Enter the length of the rectangle: "))
    b=float(input("Enter the width of the rectangle: "))

    ans=Area(a,b)
    print("The area of the rectangle is:", ans)

if __name__=="__main__":
    main()