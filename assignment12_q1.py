def is_vowel(x):
    return x in ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U')

def Check(no):
    result = list(filter(is_vowel, no))

    if result:
        print(no, "is a vowel")
    else:
        print(no, "is a consonant")

no = input("Enter a character: ")

if len(no) != 1 or not no.isalpha():
    print("Please enter a single alphabet.")
else:
    Check(no)
