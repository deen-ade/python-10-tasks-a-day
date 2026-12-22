# Dec-22-2026

# Task 1 - Create a dictionary representing a person with keys for name, age, and city. Print the values of each key.
person = {"name": "Deen", "age": 20, "city": "Freetown"}

print(person["name"])
print(person["age"])
print(person["city"])


# Task 2 - Add a new key-value pair to the dictionary for the person's job and print the updated dictionary.
person["job"] = "Student"
print(person)


# Task 3 - Update the person's age in the dictionary and print the updated dictionary.
person["age"] = 21
print(person)


# Task 4 - Remove the city key-value pair from the dictionary and print the updated dictionary.
del person["city"]
print(person)


# Task 5 - Check if a specific key (e.g., "job") is in the dictionary and print an appropriate message.
if "job" in person:
    print("Yes job is there")
else:
    print("No job")

if "city" in person:
    print("Yes city is there")
else:
    print("No city")


# Task 6 - Iterate through the dictionary and print each key-value pair.
for key, value in person.items():
    print(key, ":", value)


# Task 7 - Print the keys, values, and length of the dictionary.
print(person.keys())
print(person.values())
print(len(person))


# Task 8 - Use the get() method to retrieve values for specific keys, with a default value if the key is not found.
print(person.get("city"))
print(person.get("city", "City not found"))
print(person.get("name"))


# Task 9 - Create a dictionary representing items and their prices, then print the price of a specific item and the sum of all prices.
price = {"rice": 50, "oil": 30, "butter": 20}
print(price["rice"])
print(sum(price.values()))


# Task 10 - Create a dictionary representing subjects and their grades, then add a new subject and grade, and print each subject with its corresponding grade.
grade = {"math": 80, "english": 70, "science": 90}
grade["history"] = 60

for subject, score in grade.items():
    print(subject, ":", score)

print("Average:", sum(grade.values()) / len(grade))
