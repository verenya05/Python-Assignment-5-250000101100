# 26. Write a program to demonstrate opening a file in append and read mode (a+).

with open("demo_aplus.txt", "a+", encoding="utf-8") as f:
    f.write("Appended using a+ mode.\n")
    f.seek(0)
    print("File contents:")
    print(f.read())
