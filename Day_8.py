# Dec-23-2026

# Task 1 - Loop through a list of foods and print each food on a  new line.
foods = ["rice", "beans", "plantain", "chicken"]

for food in foods:
    print(food)


# Task 2 - Use range to print numbers from 1 to 5.
for number in range(1, 6):
    print(number)


# Task 3 - Loop through a list of prices and calculate the total cost.
prices = [10, 20, 30, 40]
total = 0

for price in prices:
    total = total + price

print(f"Total: {total}")


# Task 4 - Loop through numbers 1 to 10 and print only the even numbers.
for number in range(1, 11):
    if number % 2 == 0:
        print(number)


# Task 5 - Loop through a list of names and print them as a numbered list starting from 1.
names = ["Deen", "Ade", "Git", "Hub"]

for index, name in enumerate(names, start=1):
    print(f"{index}. {name}")


# Task 6 - Use a while loop to count down from 5 to 1, then print Blast off.
count = 5

while count > 0:
    print(count)
    count = count - 1

print("Blast off!")


# Task 7 - Loop through numbers 1 to 10, print each one, but stop completely when ypu reach 6.
for number in range(1, 11):
    if number == 6:
        break
    print(number)


# Loop through numbers 1 to 10 and print all of them except 6.
for number in range(1, 11):
    if number == 6:
        continue
    print(number)


# Task 9 - Count how many vowel are in a word by looping through each letter.
word = "programming"
vowels = 0

for letter in word:
    if letter in "aeiou":
        vowels = vowels + 1

print(f"Vowels: {vowels}")


# Task 10 - Print the multiplication table for 7, from 7 x 1 to 7 x 10.
number = 7

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

