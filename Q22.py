# 22. Write a program to demonstrate opening a file in write mode (w).

with open("demo_w.txt", "w", encoding="utf-8") as f:
    f.write("This file was opened in write mode ('w').\n")

print("Data written to demo_w.txt using write mode.")
