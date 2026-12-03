# 34. Write a program to count the occurrences of a particular word in a text file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python is simple. Python is powerful. I love Python.\n")

target = input("Enter word to count: ").lower()

with open(filename, "r", encoding="utf-8") as f:
    words = [w.strip(".,!?;:\"'").lower() for w in f.read().split()]

print(f"Occurrences of '{target}':", words.count(target))
