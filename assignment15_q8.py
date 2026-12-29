Check = lambda x: x % 3 == 0 and x % 5 == 0

def main():
    data = list(map(int, input("Enter numbers: ").split()))
    for i in range(5):
            num = int(input("Enter number: "))
            data.append(num)
    Fdata = list(filter(Check, data))

    print("Numbers:", Fdata)

if __name__ == "__main__":
    main()