# 28. Write a program to change the file pointer position using seek().

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming")

with open(filename, "r", encoding="utf-8") as f:
    f.seek(7)
    print("Pointer moved to:", f.tell())
    print("Remaining content:", f.read())
