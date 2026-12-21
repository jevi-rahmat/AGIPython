# 1
# Program to output the decimal equivalent
for i in range (2, 11):
    print(1 / i)

# 2
# Program to count to 0 based on user input
count = int(input("Enter a number: "))

if count <= 0:
    print("Please enter a number greater than zero.")
else:
    for i in range(0, count + 1):
        print(count - i)

# 3
# Program to calculate base^exp based on user input
base = int(input("Enter the base: "))
exp = int(input("Enter the exponent: "))

result = 1
for i in range(0, exp):
    result *= base

print(result)

# 4
# Program to asks a user to enter a number divisible by 2 no matter what
num = int(input("Enter a number: "))

while num % 2 != 0:
    print("The number", num, "is not divisible by 2.")
    num = int(input("Enter a number: "))

print("Congratulations! The number", num, "is divisible by 2.")