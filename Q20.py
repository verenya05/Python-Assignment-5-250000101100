# 20. Write a program to store the first 100 natural numbers in a text file.

with open("natural_numbers.txt", "w", encoding="utf-8") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")

print("First 100 natural numbers stored in natural_numbers.txt.")
