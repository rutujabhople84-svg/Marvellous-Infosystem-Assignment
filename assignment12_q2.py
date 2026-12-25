def Factors(a):
    factors=[]
    for i in range(1,a+1):
        if a%i==0:
            factors.append(i)

    return factors

f=int(input("Enter a number: "))
ans=Factors(f)
print("Factors of", f, "are:", ans)
