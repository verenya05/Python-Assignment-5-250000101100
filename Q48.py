# 48. Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

filename = "size_demo.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Checking file existence and size using os.path.\n")

if os.path.exists(filename):
    print(f"'{filename}' exists.")
    print("Size in bytes:", os.path.getsize(filename))
else:
    print(f"'{filename}' does not exist.")
