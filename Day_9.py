# Dec-25-2026

# Task 1 - Create a function that print a greeting, then call it 3 times
def greet():
    print("Hello, welcome to Python!")

greet()
greet()
greet()


# Task 2 - Create a function that takes a name and greets that person
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Deen")
greet_person("Ade")
greet_person("DeenAde")


# Task 3 - Create a function that takes two numbers and prints there sum
def add_numbers(a, b):
    print(a + b)

add_numbers(5, 3)
add_numbers(10, 20)
add_numbers(100, 50)


# Task 4 - Create a function that returns the square of a number
def square(number):
    return number * number

result = square(5)
print(result)
print(square(10))


# Task 5 - Create a function that returns True if a number is even, False if it is odd
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

print(is_even(4))
print(is_even(7))
print(is_even(10))


# Task 6 - Create a function with a defult name if no name is given
def welcome(name="friend"):
    print(f"Welcome, {name}!")

welcome("Deen")
welcome()


# Task 7 - Create a function that takes a list of prices and returns the total
def calculate_total(prices):
    total = 0
    for price in prices:
        total = total + price
    return total

print(calculate_total([10, 20, 30]))
print(calculate_total([5, 5, 5, 5]))


# Task 8 - Create a function that returns a grade based on a score
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

print(get_grade(95))
print(get_grade(82))
print(get_grade(45))


# Task 9 - Loop through numbers 1 to 10 and print only the even ones using is_even
for number in range(1, 11):
    if is_even(number):
        print(number)


    