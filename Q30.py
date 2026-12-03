# 30. Write a program to demonstrate the use of close() and check whether a file is closed.

f = open("close_demo.txt", "w", encoding="utf-8")
f.write("Testing close() method.\n")
print("Is file closed before close()?:", f.closed)
f.close()
print("Is file closed after close()?:", f.closed)
