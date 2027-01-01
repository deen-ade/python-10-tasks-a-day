# Dec-31-2026

# Task 1 - Catching a crash with try/expect.
try:
    print(10 / 0)
except:
    print("Cannot divide by zero")
print("Program still alive")


# Task 2 -Catching bad input with ValueError.
try:
    age = int(input("Age: "))
    print("Next year:", age + 1)
except ValueError:
    print("That is not a number")


# Task 3 - Catching a missing file with FileNotFoundError.
try:
    with open("missing.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File does not exist yet")


# Task 4 -Catching two different errors in one try.
try:
    num = int(input("Number: "))
    print(100 / num)
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")


# Task 5 -Running code only on success with else, and always with finally.
try:
    num = int(input("Number: "))
except ValueError:
    print("Not a number")
else:
    print("Good number:", num)
finally:
    print("Done trying")


# Task 6 - Looping until the user gives a valid number.
while True:
    try:
        age = int(input("Age: "))
    except ValueError:
        print("Try again")
    else:
        break
print("Age saved:", age)


# Task 7 - Raising your own error with raise.
try:
    age = int(input("Age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
    print("Age:", age)
except ValueError as e:
    print("Error:", e)


# Task 8 - Making a reusable safe input function.
def get_age():
    while True:
        try:
            age = int(input("Age: "))
            if age < 0:
                raise ValueError
        except ValueError:
            print("Enter a valid age")
        else:
            return age

my_age = get_age()
print("Saved:", my_age)


# Task 9 - Catching a bad list index with IndexError.
names = ["Abu", "Fatima", "Musa"]
try:
    index = int(input("Pick 0-2: "))
    print(names[index])
except ValueError:
    print("Not a number")
except IndexError:
    print("No name at that index")


# Task 10 - Loading notes safely, or starting fresh if no file exist.
try:
    with open("notes.txt", "r") as file:
        notes = file.read()
        print(notes)
except FileNotFoundError:
    print("No notes yet, starting fresh")
    notes = ""
finally:
    print("Notes app read")

    
