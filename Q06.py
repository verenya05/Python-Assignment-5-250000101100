# 6. Write a program to count the total number of characters in a text file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming\nFile Handling\n")

with open(filename, "r", encoding="utf-8") as f:
    content = f.read()

print("Total number of characters:", len(content))
