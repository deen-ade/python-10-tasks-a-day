# Dec-27-2026

# Task 1 - Create and access a tuole.
colors = ("red", "green", "blue")

print(colors[0])
print(colors[1])
print(len(colors))


# Task 2 - Try to change a tuple and catch the error.
try:
    colors[0] = "yellow"
    print(colors)
except TypeError:
    print("Cannot change a tuple")


# Task 3 - Unpack a tuple into variables.
point = (10, 20)
x, y = point

print(x)
print(y)


# Task 4 - Create a set (duplicates disappear).
numbers = {1, 2, 2, 3, 3, 3, 4}

print(numbers)
print(len(numbers))


# Task 5 - Add and remove items from a set.
fruits = {"apple", "banana", "mango"}

fruits.add("orange")
fruits.add("apple")
fruits.remove("banana")

print(fruits)


# Task 6 - Check membership in a set.
print("mango" in fruits)
print("banana" in fruits)
print("grape" in fruits)


# Task 7 - Remove duplicates from a list using a set.
names = ["Deen", "Aisha", "Deen", "Josh", "Aisha"]
unique_names = list(set(names))

print(unique_names)


# Tasks 8 - Find common and all items in two sets.
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a & b)
print(a | b)


# Tasks 9 - Find items in a but not in b
print(a - b)
print(b - a)


# Tasks 10 - Find common friends using sets
deen_friends = {"Aisha", "Josh", "Mary", "Fatima"}
aisha_friends = {"Josh", "Mary", "Ibrahim", "Kadiatu"}

common = deen_friends & aisha_friends
print(common)
print(len(common))

