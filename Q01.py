# 1. Write a Python program to open an existing text file in read mode and display its contents.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Hello World!\nWelcome to Python File Handling.\n")

f = open(filename, "r", encoding="utf-8")
print(f.read())
f.close()
