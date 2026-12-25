def Palindrome(num):
    if num == num[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")

a = input("Enter a number: ")
def main():
    Palindrome(a)
if __name__ == "__main__":
    main()