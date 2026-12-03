# 13. Write a program to write multiple lines into a file using the writelines() function.

lines = [
    "First line of text.\n",
    "Second line of text.\n",
    "Third line of text.\n",
]

with open("multiline.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

print("Multiple lines written using writelines().")
