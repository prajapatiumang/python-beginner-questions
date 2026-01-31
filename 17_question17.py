def fectorial(n):
    if(n==1 or n==0):
        return 1
    return n * fectorial(n-1)
n = int(input("Enter number: "))
print(f"your enterd numner is{n} and fectorial is {fectorial(n)}")