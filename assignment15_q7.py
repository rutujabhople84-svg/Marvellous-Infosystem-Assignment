Length = lambda x: len(x) > 5

def main():
    data = input("Enter strings separated by space: ").split()
    for i in range(5):
            num = int(input("Enter number: "))
            data.append(num)
    Fdata = list(filter(Length, data))

    print("Strings:", Fdata)

if __name__ == "__main__":
    main()