# Dec-19-2026

# Task 1 - Print numbers from 1 to 10 using a for loop.
for i in range(1, 11, 1):
    print(i)


# Task 2 - Print even numbers from 2 to 20 using a for loop.
for i in range(2, 21, 2):
    print(i)


# Task 3 - Print numbers from 10 to 1 using a for loop.
for i in range(10, 0, -1):
    print(i)


# Task 4 - Print the sum of numbers from 1 to 10 using a for loop.
total = 0

for number in range(1, 11):
    total = total + number

print(total)


# Task 5 - Print the multiplication table of 5 from 1 to 10.
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")


# Task 6 - Print numbers from 10 to 1 and then print "Blast off!"
for i in range(10, 0, -1):
    print(i)

print("Blast off!")


# Task 7 - Print even numbers from 1 to 20.
for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# Task 8 - Calculate the sum of even numbers from 1 to 20.
total = 0
for i in range(1, 21):
    if i % 2 == 0:
        total = total + i

print(total)


# Task 9 - Print numbers from 1 to 5 using a while loop.
i = 1
while i <= 5:
    print(i)
    i = i + 1


# Task 10 - Print numbers from 5 to 1 using a while loop.
i = 5
while i >= 1:
    print(i)
    i = i - 1