# 16. Write a program to demonstrate the difference between write mode and append mode.

filename = "mode_demo.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write("Line 1 in write mode.\n")

with open(filename, "w", encoding="utf-8") as f:
    f.write("Overwritten in write mode.\n")

with open(filename, "r", encoding="utf-8") as f:
    print("After second write mode ('w'):")
    print(f.read())

with open(filename, "a", encoding="utf-8") as f:
    f.write("Added in append mode.\n")

with open(filename, "r", encoding="utf-8") as f:
    print("After append mode ('a'):")
    print(f.read())
