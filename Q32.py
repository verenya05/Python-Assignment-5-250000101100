# 32. Write a program to count the number of uppercase and lowercase letters in a file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Hello World! Python 3 Programming.\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read()

upper = sum(1 for ch in text if ch.isupper())
lower = sum(1 for ch in text if ch.islower())

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
