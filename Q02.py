# 2. Write a program to read the entire contents of a file using the read() function.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python makes file handling easy.\nThis is the second line.\n")

with open(filename, "r", encoding="utf-8") as f:
    content = f.read()

print("File contents:")
print(content)
