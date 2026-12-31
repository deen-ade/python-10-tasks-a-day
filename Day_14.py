# Dec-30-2026

# Task 1 - Write a file.
file = open("notes.txt", "w")
file.write("Hello Deen\n")
file.write("Day 14\n")
file.close()
print("Saved")


# Task 2 - Read it back.
file = open("notes.txt", "r")
content = file.read()
print(content)


# Task 3 - The pro way -with.
with open("notes.txt", "r") as file:
    print(file.read())


# Task 4 - Append - add without deleting.
with open("notes.txt", "a") as file:
    file.write("I am learning python\n")

with open("notes.txt", "r") as file:
    print(file.read)


# Task 5 - Read line by line.
with open("notes.txt", "r") as file:
    for line in file:
        print("Line:", line.strip())


# Task 6 - Save a list
names = ["Deen", "Aminat", "Jack"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")


# Task 7 - Load names back into a list.
loaded = []

with open("names.txt", "r") as file:
    for line in file:
        loaded.append(line.strip())

print(loaded)


# Task 8 - Save user input.
note = input("Write a note: ")

with open("notes.txt", "a") as file:
    file.write(note + "\n")

print("Note save forever")


# Task 9 - Count lne.
with open ("notes.txt", "r") as file:
    lines = file.readlines()

print("Total notes:", len(lines))


# Task 10 - Show notes numbere.     
with open("notes.txt" "r") as file:
    for i, line in enumerate(file, 1):
        print(i, "-", line.strip())