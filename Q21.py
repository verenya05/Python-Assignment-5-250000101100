# 21. Write a program to demonstrate opening a file in read mode (r).

import os

filename = "demo_r.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Opened in read mode ('r').\n")

with open(filename, "r", encoding="utf-8") as f:
    print(f.read())
