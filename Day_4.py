# Dec-20-2026

# Task 1 - Create a function that prints a greeting message and call it twice.
def greet():

    print("Hello!")
    print("Welcome to Day 4")

greet()
greet()


# Task 2 - Create a function that takes a name as an argument and prints a personalized greeting message. Call the function twice with different names.
def greet_user(name):
    print(f"Hello {name}!")

greet_user("Deen")
greet_user("Ade")


# Task 3 - Create a function that takes two numbers as arguments and returns their sum. Call the function with two different sets of numbers and print the results.
def add_numbers(num1, num2):
    return num1 + num2

result = add_numbers(5, 3)
print(result)

result = add_numbers(10, 20)
print(result)


# Task 4 - Create a function that takes a number as an argument and returns its square. Call the function with two different numbers and print the results.
def square(num):
    return num * num

result = square(4)
print(result)

result = square(5)
print(result)


# Task 5 - Create a function that takes a number as an argument and returns True if the number is even, and False if it is odd. Call the function with two different numbers and print the results.
def is_even(num):

    if num % 2 == 0:
        return True
    else:
        return False

result = is_even(4)
print(result)

result = is_even(5)
print(result)


# Task 6 - Create a function that takes two numbers and an operation (add, subtract, multiply, divide) as arguments and returns the result of the operation. Call the function with different sets of numbers and operations and print the results.
def calculate(a, b, operation):

    if operation == "add":
        return a + b
    
    elif operation == "subtract":
        return a - b
    
    elif operation == "multiply":
        return a * b
    elif operation == "divide":

        if b != 0:
            return a / b
        
        else:
            return "Cannot divide by zero"
        
    else:
        return "Invalid operation"

print(calculate(10, 5, "add"))
print(calculate(10, 5, "subtract"))
print(calculate(10, 5, "multiply"))
print(calculate(10, 5, "divide"))


# Task 7 - Create a function that takes a score (0-100) as an argument and returns the corresponding letter grade (A, B, C, D, F). Call the function with different scores and print the results.
def get_grade(score):

    if score >= 90:
        return "A"
    
    elif score >= 80:
        return "B"
    
    elif score >= 70:
        return "C"
    
    elif score >= 60:
        return "D"
    
    else:
        return "F"

print(get_grade(95))
print(get_grade(85))
print(get_grade(75))
print(get_grade(65))
print(get_grade(55))


# Task 8 - Create a function that takes a first name and last name as arguments and returns the full name. Call the function with different names and print the results.
def full_name(first_name, last_name):
    return f"{first_name} {last_name}"

print(full_name("Deen", "Ade"))


# Task 9 - Create a function that takes a number as an argument and returns True if the number is positive, and False if it is negative. Call the function with different numbers and print the results.
def is_positive(num):

    if num > 0:
        return True
    
    else:
        return False

print(is_positive(5))
print(is_positive(-3))


# Task 10 - Create a function that takes three numbers as arguments and returns their average. Call the function with different sets of numbers and print the results.
def average(a, b, c):
    return (a + b + c) / 3

print(average(10, 20, 30))
print(average(5, 15, 25))
print(average(1, 2, 3))
