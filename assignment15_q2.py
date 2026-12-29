Even = lambda x: x % 2 == 0

def main():
    data = list(map(int, input("Enter numbers: ").split()))
    for i in range(5):
                num = int(input("Enter number: "))
                data.append(num)
        
                result = list(filter(Even, data))
        

    print("Even numbers:", result)

if __name__ == "__main__":
    main()