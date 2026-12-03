# 5. Write a program to read all lines of a file using the readlines() function.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Line 1\nLine 2\nLine 3\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("List of lines:", lines)
for line in lines:
    print(line.strip())
