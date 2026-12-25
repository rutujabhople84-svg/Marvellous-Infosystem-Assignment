def Prime(no):
    if(no<=1):
        print("not prime")
    factor=0    
    for i in range(2,no):
        if(no%i)==0:
            factor=factor+1

    if(factor==0):
        print("prime")
    else:
        print("not prime")  

def main():
    print("enter a number: ")
    call=int(input())
    Prime(call)

if __name__=="__main__":
    main()
        