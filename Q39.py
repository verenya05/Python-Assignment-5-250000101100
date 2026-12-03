# 39. Write a program to read a file and write its contents into another file in reverse character order.

import os

src_file = "sample.txt"
dst_file = "reversed_output.txt"

if not os.path.exists(src_file):
    with open(src_file, "w", encoding="utf-8") as f:
        f.write("Python Programming\n")

with open(src_file, "r", encoding="utf-8") as src:
    content = src.read()

with open(dst_file, "w", encoding="utf-8") as dst:
    dst.write(content[::-1])

print(f"Reversed content written to {dst_file}.")
