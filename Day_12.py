# Dec-28-2026

# Task 1 -  Make a function.
def greet():
    print("Hello Deen")

greet()
greet()


# Task 2 - Function with input.
def greet_name(name):
    print("Hello", name)

greet_name("Aisha")
greet_name("Josh")


# Task 3 - Return a value.
def add(a, b):
    return a + b

result = add(5, 3)
print(result)
print(add(10, 20))


# Task 4 - Check if even.
def is_even(num):
    return num % 2 == 0

print(is_even(4))
print(is_even(7))


# Task 5 - Default value.
def greet_country(name, country="Sierra Leone"):
    print(name, "is from", country)

greet_country("Deen")
greet_country("Josh", "Ghana")


# Task 6 - Total of list.
def total(numbers):
    return sum(numbers)

print(total([10, 20, 30]))
print(total([5, 5, 5, 5]))


# Task 7 - Check pass or fail.
def check_grade(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"

print(check_grade(80))
print(check_grade(30))


# Task 8 - Convert dollars to leones.
def to_leones(dollars):
    return dollars * 23

print(to_leones(10))
print(to_leones(100))


# Task 9 - Average of numbers.
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([10, 20, 30]))
print(average([50, 60, 70, 80]))


# Task 10 - Mini Calculator
def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b

print(calculate(10, 5, "+"))
print(calculate(10, 5, "*"))
print(calculate(10, 5, "/"))
