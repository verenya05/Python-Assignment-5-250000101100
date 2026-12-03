# 25. Write a program to demonstrate opening a file in write and read mode (w+).

with open("demo_wplus.txt", "w+", encoding="utf-8") as f:
    f.write("Written using w+ mode.\n")
    f.seek(0)
    print("Read from w+ file:", f.read().strip())
