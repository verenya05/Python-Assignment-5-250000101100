# 33. Write a program to count the number of digits and special characters in a text file.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Room 101, Roll No: 250000101094 @ VMSB UTU!\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read()

digits = 0
special = 0
for ch in text:
    if ch.isdigit():
        digits += 1
    elif not ch.isalpha() and not ch.isspace():
        special += 1

print("Digits:", digits)
print("Special characters:", special)
