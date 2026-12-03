# 49. Write a program to rename a text file and then display its contents.

import os

old_name = "original_text.txt"
new_name = "updated_text.txt"

with open(old_name, "w", encoding="utf-8") as f:
    f.write("This text belongs to the renamed file.\n")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
print(f"File renamed from '{old_name}' to '{new_name}'.")

with open(new_name, "r", encoding="utf-8") as f:
    print("Contents of renamed file:")
    print(f.read())
