# 31. Write a program to count the number of vowels in a text file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming is Awesome!\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read().lower()

vowel_count = sum(1 for ch in text if ch in "aeiou")
print("Total number of vowels:", vowel_count)
