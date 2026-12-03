# 24. Write a program to demonstrate opening a file in read and write mode (r+).

import os

filename = "demo_rplus.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Hello World\n")

with open(filename, "r+", encoding="utf-8") as f:
    print("Before writing:", f.read().strip())
    f.write("Added via r+ mode.\n")
    f.seek(0)
    print("After writing:", f.read().strip())
