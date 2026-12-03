# 12. Write a program to write five student names into a text file.

students = ["Aarav", "Priya", "Rohan", "Sneha", "Tanmay"]

with open("students.txt", "w", encoding="utf-8") as f:
    for name in students:
        f.write(name + "\n")

print("Five student names written to students.txt.")
