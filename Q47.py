# 47. Write a program to check whether a specified path represents a file or directory.

import os

path = input("Enter a path: ")

if os.path.isfile(path):
    print(f"'{path}' is a file.")
elif os.path.isdir(path):
    print(f"'{path}' is a directory.")
else:
    print(f"'{path}' does not exist or is neither a regular file nor a directory.")
