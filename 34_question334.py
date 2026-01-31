def f_to_c(f):
    return 5*(f-32)/9

f = int(input("Enter number: "))
c = f_to_c(f)
print(f"{round(c, 2)}°C")



def C_to_F(c):
    return (c+32)*9/5

c = int(input("Enter numbre: "))
f = C_to_F(c)
print(f"{round(f, 2)}°F")
