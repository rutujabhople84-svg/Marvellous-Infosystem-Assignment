Even = lambda x: x % 2 == 0

def main():
    data = []

    for i in range(5):
        num = int(input("Enter number: "))
        data.append(num)

    Fdata = (list(filter(Even, data)))

    print("Even numbers:", Fdata)
    print("Count of even numbers:", Fdata)

if __name__ == "__main__":
    main()