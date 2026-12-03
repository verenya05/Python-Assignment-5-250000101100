# 41. Write a program to check whether a specified file exists using standard file-related functions.

import os

filename = input("Enter filename to check: ")

if os.path.exists(filename):
    print(f"'{filename}' exists.")
else:
    print(f"'{filename}' does not exist.")
