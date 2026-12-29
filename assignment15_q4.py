from functools import reduce

Add = lambda x, y: x + y

def main():
    data = list(map(int, input("Enter numbers: ").split()))
    for i in range(5):
            num = int(input("Enter number: "))
            data.append(num)
    Rdata = reduce(Add, data)

    print("Addition:", Rdata)

if __name__ == "__main__":
    main()