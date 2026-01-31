# Program to check if a number is a perfect number

# Take input from the user
num = int(input("Enter a number: "))

# Initialize sum of divisors
sum_of_divisors = 0

# Find divisors (excluding the number itself)
for i in range(1, num):
    if num % i == 0:
        sum_of_divisors += i

# Check if sum of divisors equals the number
if sum_of_divisors == num:
    print(num, "is a Perfect Number")
else:
    print(num, "is NOT a Perfect Number")
