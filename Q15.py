# 15. Write a program to append additional text to an existing file.

import os

filename = "notes.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Initial note.\n")

extra_text = input("Enter text to append: ")
with open(filename, "a", encoding="utf-8") as f:
    f.write(extra_text + "\n")

with open(filename, "r", encoding="utf-8") as f:
    print("Updated file contents:")
    print(f.read())
