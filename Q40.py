# 40. Write a program to merge the contents of two text files into a third file.

import os

file1 = "file1.txt"
file2 = "file2.txt"
merged_file = "merged.txt"

if not os.path.exists(file1):
    with open(file1, "w", encoding="utf-8") as f:
        f.write("Contents of first file.\n")

if not os.path.exists(file2):
    with open(file2, "w", encoding="utf-8") as f:
        f.write("Contents of second file.\n")

with open(file1, "r", encoding="utf-8") as f1, open(file2, "r", encoding="utf-8") as f2:
    data1 = f1.read()
    data2 = f2.read()

with open(merged_file, "w", encoding="utf-8") as out:
    out.write(data1 + data2)

print(f"Merged {file1} and {file2} into {merged_file}.")
