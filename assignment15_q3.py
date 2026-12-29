Odd = lambda x: x % 2 != 0

def main():
    data = list(map(int, input("Enter numbers: ").split()))
    for i in range(5):
                    num = int(input("Enter number: "))
                    data.append(num)
            
    result = list(filter(Odd, data))

    print("Odd numbers:", result)

if __name__ == "__main__":
    main()