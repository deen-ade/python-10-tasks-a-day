# Dec-22-2026

# Task 1 - Create a list of fruits and print the entire list, the first fruit, and the last fruit.
fruits = ["apple", "banana", "mango"]

print(fruits)
print(fruits[0])
print(fruits[-1])


# Task 2 - Add a new fruit to the list and print the updated list and its length.
fruits = ["apple", "banana", "mango"]
fruits.append("orange")
print(fruits)
print(len(fruits))


# Task 3 - Print each fruit in the list using a for loop.
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)


# Task 4 - Calculate the sum of all numbers in a list.
numbers = [10, 20, 30, 40]
total = 0

for number in numbers:
    total = total + number
print(total)


# Task 5 - Find the maximum and minimum numbers in a list.
numbers = [10, 20, 30, 40]

print(max(numbers))
print(min(numbers))


# Task 6 - Check if a specific fruit is in the list.
fruits = ["apple", "banana", "mango"]

if "banana" in fruits:
    print("Yes banana is there")
else:
    print("No banana is not there")


# Task 7 - Modify the list by removing a fruit, adding a new fruit, and removing the first fruit.
fruits = ["apple", "banana", "mango"]
fruits.remove("banana")
fruits.append("orange")
fruits.pop(0)
print(fruits)


# Task 8 - Sort the list of numbers in ascending and descending order.
numbers = [20, 40, 30, 10]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)


# Task 9 - Count occurrences of a specific number and find the length of the list.  
numbers = [10, 20, 10, 30, 10]
print(numbers.count(10))
print(len(numbers))


# Task 10 - Create a shopping list, add an item, remove an item, sort the list, and print each item.    
shopping = ["rice", "oil", "bread", "sugar", "salt"]
shopping.append("milk")
shopping.remove("sugar")
shopping.sort()

for item in shopping:
    print(item) 
