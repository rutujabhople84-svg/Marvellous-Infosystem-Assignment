Odd = lambda no : no%5==0 

def main():
    no = int(input("Enter number: "))
    
    print("Divisibale By 5:", Odd(no))

if __name__ == "__main__":
    main()