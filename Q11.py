# 11. Write a program to create a new text file and write a welcome message into it.

with open("welcome.txt", "w", encoding="utf-8") as f:
    f.write("Welcome to Python Programming!\n")

print("Welcome message written to welcome.txt successfully.")
