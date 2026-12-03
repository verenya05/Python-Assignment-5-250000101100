# 23. Write a program to demonstrate opening a file in append mode (a).

with open("demo_a.txt", "a", encoding="utf-8") as f:
    f.write("This line was added using append mode ('a').\n")

with open("demo_a.txt", "r", encoding="utf-8") as f:
    print(f.read())
