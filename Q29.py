# 29. Write a program to read a file from a specified file pointer position.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Welcome to Python file handling tutorial.")

pos = int(input("Enter starting byte/character position: "))

with open(filename, "r", encoding="utf-8") as f:
    f.seek(pos)
    print("Content from position", pos, ":")
    print(f.read())
