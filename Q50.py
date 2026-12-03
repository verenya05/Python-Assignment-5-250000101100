# 50. Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os

filename = "temp_lifecycle.txt"

f = open(filename, "w", encoding="utf-8")
f.write("Hello! This file demonstrates the complete file lifecycle.\n")
f.close()

f = open(filename, "r", encoding="utf-8")
print("File contents:", f.read().strip())
f.close()

os.remove(filename)
print(f"File '{filename}' deleted. Exists now?:", os.path.exists(filename))
