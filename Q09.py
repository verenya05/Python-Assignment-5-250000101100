# 9. Write a program to display only those lines of a file that contain a particular word.

import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python is fun.\nJava is verbose.\nPython is versatile.\n")

search_word = input("Enter word to search: ")

with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if search_word in line:
            print(line, end="")
