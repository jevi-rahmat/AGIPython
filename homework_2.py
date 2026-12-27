# Rahmat Jevi
# 2.2
# Dec 11, 2026
# homework_1.py

import math
import random
import cmath

##### Template for Homework 2, exercises 2.0 - 2.5  ######

# **********  Exercise 2.0 **********

def f1(x):
    print(x + 1)

def f2(x):
    return x + 1

# **********  Exercise 2.1 **********

# Define your function here
def rps(player1, player2):

    if player1 != "rock" and \
        player1 != "paper" and \
        player1 != "scissors":
        print("This is not a valid object selection")

    if player2 != "rock" and \
    player2 != "paper" and \
    player2 != "scissors":
        print("This is not a valid object selection")

    # Game Logic
    if player1 == player2:
        print("It's a tie.")
    elif player1 == "rock" and player2 == "paper":
        print("Player 2 wins.")
    elif player1 == "rock" and player2 == "scissors":
        print("Player 1 wins.")
    elif player1 == "paper" and player2 == "rock":
        print("Player 1 wins.")
    elif player1 == "paper" and player2 == "scissors":
        print("Player 2 wins.")
    elif player1 == "scissors" and player2 == "rock":
        print("Player 2 wins.")
    elif player1 == "scissors" and player2 == "paper":
        print("Player 1 wins.")

# Test Cases for Exercise 2.1
rps("rock", "paper")
rps("scissors", "paper")
rps("paper", "scissor") # Invalid parameter

# ********** Exercise 2.2 **********

# Define is_divisible function here
def is_divisible(m, n):
    if n == 0:
        return "Can't divide by zero."

    if m % n == 0:
        return True
    else:
        return False

# Test cases for is_divisible
## Provided for you... uncomment when you're done defining your function

print(is_divisible(10, 5))  # This should return True
print(is_divisible(18, 7))  # This should return False
print(is_divisible(42, 42))  # What should this return?

# Define not_equal function here
def not_equal(m, n):
    if m == n:
        return False
    else:
        return True

# Test cases for not_equal
print(not_equal(10, 5))
print(not_equal(10, 10))

# ********** Exercise 2.3 **********

## 1 - multadd function
def multadd(a, b, c):
    return a * b + c

## 2 - Equations
math.sin(math.pi / 4) + (math.cos(math.pi / 4) / 2)
math.ceil(276 / 19) + (2 * math.log(12, 7))

# Test Cases
angle_test = math.sin(math.pi / 4) + (math.cos(math.pi / 4) / 2)
print("sin(pi/4) + cos(pi/4)/2 is:")
print(angle_test)

ceiling_test = math.ceil(276 / 19) + (2 * math.log(12, 7))
print("ceiling(276/19) + 2 log_7(12) is:")
print(ceiling_test)

## 3 - yikes function
def yikes(x):
    return (x * math.e ** (-x)) + (math.sqrt(1 - math.e ** (-x)))

# Test Cases
x = 5
print("yikes(5) =", yikes(x))

# ********** Exercise 2.4 **********

## 1 - rand_divis_3 function
def rand_divis_3():
    # Generate a number (0 - 100)
    num = random.randint(1, 100)
    print(num)

    # Divisible by 3
    if num % 3 == 0:
        return True
    else:
        return False

# Test Cases
print(rand_divis_3())
print(rand_divis_3())

## 2 - roll_dice function - remember that a die's lowest number is 1;
                            #its highest is the number of sides it has
def roll_dice(side, roll):
    for i in range(0, roll):
        print(random.randint(1, side))

    print("That's all")

# Test Cases
roll_dice(6, 3)

# ********** Exercise 2.5 **********

# code for roots function
def roots(a, b, c):
    # Check the discriminant
    complex = False
    if b**2 - 4*a*c < 0:
        print("Complex root")
        complex = True

    if complex:
        # Find the complex root
        positive_solution = (-b + cmath.sqrt(b ** 2 - 4 * a * c)) / (2 * a)
        negative_solution = (-b - cmath.sqrt(b ** 2 - 4 * a * c)) / (2 * a)
    else:
        # Find the root
        positive_solution = (-b + math.sqrt(b ** 2 - 4 * a * c)) / (2 * a)
        negative_solution = (-b - math.sqrt(b ** 2 - 4 * a * c)) / (2 * a)

    return positive_solution, negative_solution

# Test Cases
print(roots(1, -5, 6))
print(roots(1, -5, 6))
print(roots(1, -2, 5))
