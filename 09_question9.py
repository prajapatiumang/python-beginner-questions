a = int(input("Enter number1: "))
b = int(input("Enter number2: "))
c = int(input("Enter number3: "))

if(a>b and a>c):
    print(f"Largest number is a {a}")
    
elif(b>a and b>c):
    print(f"Largest number is b {b}")
    
elif(c>a and c>b):
    print(f"Largest number is c {c}")
    
print("Thank You This Program")