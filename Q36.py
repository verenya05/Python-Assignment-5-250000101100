# 36. Write a program to find the longest word in a text file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python programming encourages readability and simplicity.\n")

with open(filename, "r", encoding="utf-8") as f:
    words = [w.strip(".,!?;:\"'") for w in f.read().split()]

if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))
else:
    print("The file is empty.")
