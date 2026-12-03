# 3. Write a program to read only the first 10 characters from a file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment\n")

with open(filename, "r", encoding="utf-8") as f:
    first_10 = f.read(10)

print("First 10 characters:", first_10)
