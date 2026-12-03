# 7. Write a program to count the total number of lines in a text file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Line 1\nLine 2\nLine 3\nLine 4\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("Total number of lines:", len(lines))
