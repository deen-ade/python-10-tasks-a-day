# Dec-17-2026

# Task 1 - Ask user for their name and greet them with a welcome message.
User_name = input("Enter your name: ")
print(f"Hello {User_name}, Welcome back!")


# Task 2 - Ask user for their age and tell them how old they will be next year.
User_age = int(input("Enter your age: "))
print(f"Next year you will be {User_age + 1} years old ")


# Task 3 - Ask user for two numbers and print the sum of those numbers.
number1 = int(input("Enter first number: ")) 
number2 = int(input("Enter second number: "))
print(f"The answer is {number1 + number2} ")


# Task 4 - Ask user for their favourite food and tell them you love it too.
User_fav_food = input("What is your favourite food? ")
print(f"I love {User_fav_food} too!")


# Task 5 - Ask user for a number and tell them if it is even or odd.
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"Even")

else:
    print(f"Odd")


# Task 6 - Ask user for their date of birth and tell them their zodiac sign.
year_of_birth = int(input("Enter your date of birth: "))
zodiac_signs = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
position = (year_of_birth - 4) % 12
zodiac_sign = zodiac_signs[position]
print(f"Your zodiac sign is {zodiac_sign}")


# Task 7 - Ask user for two numbers and print the sum, difference, product, and quotient of those numbers.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(f"{num1 + num2}, {num1 - num2}, {num1 * num2}, {num1 / num2}")


# Task 8 - Ask user for two numbers and print which one is bigger.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print(f"The first number is bigger")

elif num2 > num1:
    print(f"The second number is bigger")

else:
    print(f"Both are equal")


# Task 9 - Ask user for their score and tell them if they passed or failed.
User_score = int(input("Enter your score: "))

if User_score >= 50:
    print(f"Congratulation You pass!.")

else:
    print(f"Sorry, Try Again.")


# Task 10 - Print numbers from 10 to 1 using a for loop.
for i in range(10, 0, -1):
    print(i)
