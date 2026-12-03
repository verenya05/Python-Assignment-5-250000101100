# 42. Write a program to display the name and other available information of a file using appropriate file-related functions.

import os

filename = "info_demo.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Sample file information demo.\n")
    print("File Name:", f.name)
    print("File Mode:", f.mode)
    print("Is Closed:", f.closed)

print("Absolute Path:", os.path.abspath(filename))
print("File Size (bytes):", os.path.getsize(filename))
print("Is Closed now:", f.closed)
