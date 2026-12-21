# Input name
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

# Input date of birth
print("Enter your date of birth: ")
month = int(input("Month? "))
day = int(input("Day? "))
year = int(input("Year? "))

# Janury and February are months 13 and 14 of previous year
if month < 3:
    month += 12
    year -= 1

# Parse the month using:
# March = 1
# April = 2
# May = 3
# June = 4
# July = 5
# August = 6
# September = 7
# October = 8
# November = 9
# December = 10
# January = 11
# February = 12
A = month

# Parse the day
B = day

# Parse the year (the last two digits from year)
C = year % 100

# Parse the century (the first two digits from year)
D = year // 100

# Zeller's algorithm
W = (13 * A - 1) / 5
X = C // 4
Y = D // 4
Z = W + X + Y + B + C - 2 * D
R = Z % 7

R = int(R)
if R <= 0:
    R += 7

print(R)