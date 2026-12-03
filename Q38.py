# 38. Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

import os

src_file = "sample.txt"
dst_file = "uppercase_output.txt"

if not os.path.exists(src_file):
    with open(src_file, "w", encoding="utf-8") as f:
        f.write("Hello World! Welcome to Python.\n")

with open(src_file, "r", encoding="utf-8") as src:
    content = src.read()

with open(dst_file, "w", encoding="utf-8") as dst:
    dst.write(content.upper())

print(f"Converted content written to {dst_file}.")
