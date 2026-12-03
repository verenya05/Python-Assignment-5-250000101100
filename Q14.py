# 14. Write a program to accept text from the user and store it in a file.

user_text = input("Enter text to store in file: ")

with open("user_input.txt", "w", encoding="utf-8") as f:
    f.write(user_text + "\n")

print("Text saved to user_input.txt.")
