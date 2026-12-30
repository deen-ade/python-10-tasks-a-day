# Dec-29-2026

# Task 1 - Make a dictionary.
person = {"name": "Deen", "age": 20, "city": "Freetown"}

print(person)
print(person["name"])
print(person["age"])


# Task 2 - Add and change.
person["job"] = "Developer"
person["age"] = 21

print(person)


# Task 3 - Delete and get.
del person["city"]

print(person)
print(person.get("phone", "No phone"))


# Task 4 - Loop.
for key, value in person.items():
    print(key, "=", value)


# Task 5 - Check key.
if "name" in person:
    print("Name found")

print(list(person.keys()))
print(list(person.values()))


# Task 6 - Shop prices.
prices = {"rice": 50, "oil": 30, "sugar": 20}

print(prices["rice"])
print(prices["rice"] + prices["oil"])


# Task 7 - Grades.
grades = {"Math": 80, "English": 70, "science": 90}

total = sum(grades.values())
print("Total:", total)
print("Average:", total / len(grades))


# Task 8 - List of dictionaries.
students = [
    {"name": "Deen", "score": 90},
    {"name": "Ade", "score": 85},
    {"name": "DeenAde", "score": 70}
]

for s in students:
    print(s["name"], s["score"])


# Task 9 - Best student.
best = max(students, key=lambda s: s["score"])
print("Best:", best["name"], best["score"])


# Task 10 - Phonebook.
contacts = {"Deen": "076000000", "Ade": "077000000"}

def find(name):
    return contacts.get(name, "Not found")

print(find("Deen"))
print(find("Musa"))
