# 46. Write a program to display all filenames present in a specified directory.

import os

path = input("Enter directory path (leave blank for current directory): ").strip() or "."

if os.path.isdir(path):
    print("Entries in", os.path.abspath(path), ":")
    for entry in os.listdir(path):
        print(entry)
else:
    print("Invalid directory path.")
