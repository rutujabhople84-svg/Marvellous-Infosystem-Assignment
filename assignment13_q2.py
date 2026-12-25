def Area(r):
    Area=3.14*r*r

    return Area

def main():
    r=float(input("Enter the radius of the circle: "))

    ans=Area(r)
    print("The area of the circle is:", ans)

if __name__=="__main__":
    main()