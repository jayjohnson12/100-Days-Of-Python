# -----------------------------
# Day 1 – Python Basics
# -----------------------------

# 1️⃣ Print statements
# Prints a simple string to the screen
print("Hello World")

# Prints multiple lines using the newline character \n
print("Hello World\nHello World")

# 2️⃣ String concatenation
# Combines two strings directly
print("Hello" + "Angela")

# Adds a space manually between strings
print("Hello " + "Angela")

# Adds a space inside the second string
print("Hello " + " Angela")

# Using triple quotes inside concatenation (less common)
print("Hello " +  " " "Angela")

# 3️⃣ Taking input from the user
# Prompts the user to enter their name and stores it in a variable
name = input("What is your name? ")

# Prints the user's input
print(name)

# 4️⃣ Reassigning a variable
# You can change the value of a variable at any time
name = "John"
print(name)

# 5️⃣ Using len() to get the length of input
# Counts how many characters are in the user's input
print(len(input("What is your name? ")))

# 6️⃣ Storing input in a variable first
# This is useful if you want to use the input multiple times
username = input("What is your name? ")
length = len(username)  # Store the length of the username
print(length)           # Prints the length of the username

