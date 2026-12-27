# Dec-26-2026

# Task 1 - Create a dictionary and print its value.
person = {
    "name": "Deen",
    "age":20,
    "city": "Freetown"
}

print(person["name"])
print(person["age"])
print(person["city"])


# Task 2 - Add a new key and update an existing value.
person["job"] = "Student"
person["age"] = 21

print(person)


# Task 3 - Use .get() to safely access values.
print(person.get("name"))
print(person.get("phone"))
print(person.get("phone", "No phone saved"))


# Task 4 - Loop through keys and values with .items().
for key, value in person.items():
    print(key, ":", value)


# Task 5 - Check if a key exists and delete a key.
if "job" in person:
    print("job found:", person["job"])

del person["job"]
print(person)


# Task 6 - Calculate the average grade from a dictionary.
grades = {
    "Math": 85,
    "English": 90,
    "Science": 70,
}

total = 0 
for score in grades.values():
    total = total + score

average = total / len(grades)
print("Average", average)


# Task 7 - Loop through a list of student dictionaries.
students = [
    {"name": "Deen", "age": 20},
    {"name": "Deen", "age": 19},
    {"name": "Deen", "age": 22}
]

for student in students:
    print(student["name"], "is", student["age"])


# Task 8 - Count how many times each fruit appears.
fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]

count = {}
for fruit in fruits:
    count[fruit] = count.get(fruit, 0) + 1

print(count)


# Task 9 - Access value in a nested dictionary.
user = {
    "name": "Deen",
    "address": {
        "city": "Freetown", "country": "Sierra Leone"
    }
}

print(user["name"])
print(user["address"]["city"])
print(user["address"]["country"])


# Task 10 - Search a phonebook dictionary with function.
phonebook = {
    "Deen": "076-111-111",
    "Ade": "076-222-111",
    "DeeaAde": "076-333-111"
}

def find_number(name):
    if name in phonebook:
        return phonebook[name]
    else:
        return "Contact not found"

print(find_number("Deen"))
print(find_number("Mary"))