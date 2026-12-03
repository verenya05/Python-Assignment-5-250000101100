# 27. Write a program to display the current file pointer position using tell().

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming File Handling")

with open(filename, "r", encoding="utf-8") as f:
    print("Initial pointer position:", f.tell())
    f.read(6)
    print("Pointer position after reading 6 characters:", f.tell())
