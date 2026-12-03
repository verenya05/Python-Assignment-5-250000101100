# 35. Write a program to search for a specific word in a file and display whether it exists.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python file handling allows reading and writing files.\n")

word = input("Enter word to search: ")

with open(filename, "r", encoding="utf-8") as f:
    content = f.read()

if word in content.split():
    print(f"The word '{word}' exists in the file.")
else:
    print(f"The word '{word}' does not exist in the file.")
