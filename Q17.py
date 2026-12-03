# 17. Write a program to copy the contents of one text file into another file.

import os

source_file = "source.txt"
dest_file = "destination.txt"

if not os.path.exists(source_file):
    with open(source_file, "w", encoding="utf-8") as f:
        f.write("This content is in the source file.\nLine 2 of source file.\n")

with open(source_file, "r", encoding="utf-8") as src:
    data = src.read()

with open(dest_file, "w", encoding="utf-8") as dst:
    dst.write(data)

print(f"Contents copied from {source_file} to {dest_file}.")
