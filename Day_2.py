# Dec-18-2026

# Task 1 - Ask user for their name and age, then greet them with a welcome message including their age.
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
print(f"Hello {user_name}, you are {user_age} years old!")


# Task 2 - Ask user for the length and width of a rectangle and calculate the area.
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))
area = length * width
print(f"The area is {area}")


# Task 3 - Ask user for a temperature in Celsius and convert it to Fahrenheit.
celsius = int(input("Enter the temperature: "))
Fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}C is {Fahrenheit}°F")


# Task 4 - Ask user for a number and determine if it is positive, negative, or zero.
number = int(input("Enter a number: "))

if number > 0:
    print(f"Positive")

elif number < 0:
    print(f"Negative")

else:
    print(f"Zero")


# Task 5 - Ask user for a number and print its multiplication table up to 10.
number = int(input("Enter a number: "))
             
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# Task 6 - Ask user for a number and print the sum of all numbers from 1 to that number.
n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total = total + i
    print(total)


# Task 7 - Ask user for a letter and determine if it is a vowel or consonant.
letter = input("Enter a letter: ").lower()

if letter in "aeiou":
    print("Vowel")

else:
    print("Consonant")


# Task 8 - Ask user for three numbers and print the largest.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print(f"{a} is the largest number")
elif b > a and b > c:
    print(f"{b} is the largest number")
else:
    print(f"{c} is the largest number")


# Task 9 - Ask user for a number and print all numbers from 1 to that number.
n = int(input("Enter a number: "))
i = 1
while i <= n:
    print(i)
    i = i + 1


# Task 10 - Implement a simple number guessing game.
secret = 7
guess = int(input("Guess a number: "))

while guess != secret:
    print("Wrong! Try again.")
    guess = int(input("Guess a number: "))

print("Congratulations! You guessed the number.")