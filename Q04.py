# 4. Write a program to read a file line by line using the readline() function.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("First line\nSecond line\nThird line\n")

with open(filename, "r", encoding="utf-8") as f:
    line = f.readline()
    while line:
        print(line, end="")
        line = f.readline()
