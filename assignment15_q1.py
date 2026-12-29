Square = lambda x: x ** 2

def main():
    data =list(map(int, input("Enter numbers : ").split()))
    print("Input Data : ", data)

    for i in range(5):
            num = int(input("Enter number: "))
            data.append(num)
    
            result = list(map(Square, data))
    
    Mdata = (list(map(Square, data)))
    print("Data after map : ", Mdata)



if __name__ == "__main__":
    main()