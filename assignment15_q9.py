from functools import reduce

Product = lambda x, y: x * y

def main():
    data = []

    for i in range(5):
        num = int(input("Enter number: "))
        data.append(num)

    
    Rdata = (reduce(Product, data))
    print("Data after reduced", Rdata)

if __name__ == "__main__":
    main()