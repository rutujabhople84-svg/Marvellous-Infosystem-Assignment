def Operations(No1,No2):
    Addition=No1+No2
    Subtraction=No1-No2 
    Multiplication=No1*No2
    Division=No1/No2
    return Addition, Subtraction, Multiplication, Division

def main():
    
    Value1=int(input("Enter first number:"))
    Value2=int(input("Enter second number:"))

    Add = Operations(Value1,Value2)
    Sub = Operations(Value1,Value2)
    Mul = Operations(Value1,Value2) 
    Div = Operations(Value1,Value2)

    print("Addition is:",Add)
    print("Subtraction is:",Sub)
    print("Multiplication is:",Mul)
    print("Division is:",Div)

if __name__ == "__main__":
    main()