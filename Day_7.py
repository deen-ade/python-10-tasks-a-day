# Dec-23-2026

# Task 1 - Create a string variable representing a name and print the first character, second character, last character, first two characters, and the length of the string.
name = "Deen"

print(name[0])
print(name[1])
print(name[-1])
print(name[0:2])
print(len(name))


# Task 2 - Convert the string to uppercase and lowercase, and capitalize the first letter of each word.
print(name.upper())
print(name.lower())

sentence = "i love python programming"
print(sentence.title())
print(sentence.capitalize())


# Task 3 - Strip whitespace from the beginning and end of a string, and replace a specific word in the string with another word.
messy = "    hello world    "
print(messy)
print(messy.strip())

print(sentence.replace("python", "java"))


# Task 4 - Split a string into a list of words and print the list, the number of words, and then join the list back into a string.
words = sentence.split()
print(words)
print(len(words))

joined = "_".join(words)
print(joined)


# Task 5 - Check if a specific substring is in the string, and check if the string starts or ends with a specific substring. Also, count the occurrences of a specific character in the string. 
print("python" in sentence)
print("java" in sentence)
print(sentence.startswith("i"))
print(sentence.endswith("programming"))
print(sentence.count("o"))  


# Task 6 - Use f-strings to format and print a message that includes the name and age of a person, and also print the length of the name in uppercase.
age = 20  
print(f"My name is {name} and I am {age} years old.")
print(f"Next year, I will be {age + 1} years old.")
print(f"{name.upper()} has {len(name)} letters")


# Task 7 - Iterate through each character in the string and print it, then reverse the string and print it.
for letter in name:
    print(letter)

print(name[::-1])  # Reverse the string


# Task 8 - 
print(sentence.find("python"))
print(sentence.find("java"))

print("123".isdigit())
print("abc".isalpha())
print("abc123".isalnum())


# Task 
email = "   DEEN@GMAIL.COM   "
clean_email = email.strip().lower()

print(clean_email)
print(clean_email.endswith("@gmail.com"))
print(clean_email.split("@"))


# Task 10 
full_name = "   deen ade   "
clean_name = full_name.strip().title()
parts = clean_name.split()

print(clean_name)
print(f"First: {parts[0]}")
print(f"Last: {parts[1]}")
print(f"Initials: {parts[0][0]}.{parts[1][0]}.")



