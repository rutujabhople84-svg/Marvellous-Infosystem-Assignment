from functools import reduce

Minimum = lambda x, y: x if x < y else y

def main():
    data = list(map(int, input("Enter numbers: ").split()))
    for i in range(5):
            num = int(input("Enter number: "))
            data.append(num)
    Rdata = reduce(Minimum, data)

    print("Minimum:", Rdata)

if __name__ == "__main__":
    main()