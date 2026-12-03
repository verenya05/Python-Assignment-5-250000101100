# 18. Write a program to write student details such as name, roll number and marks into a file.

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
marks = input("Enter marks: ")

with open("student_details.txt", "w", encoding="utf-8") as f:
    f.write(f"Name: {name}\n")
    f.write(f"Roll Number: {roll_no}\n")
    f.write(f"Marks: {marks}\n")

print("Student details saved to student_details.txt.")
