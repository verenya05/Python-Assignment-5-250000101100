# 44. Write a program to delete an existing file using the os module.

import os

filename = "delete_me.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Temporary file for deletion demo.\n")

if os.path.exists(filename):
    os.remove(filename)
    print(f"Deleted '{filename}' successfully.")
else:
    print(f"'{filename}' not found.")
