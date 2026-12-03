# 45. Write a program to create a new directory using the os module.

import os

dir_name = "sample_directory"

if not os.path.exists(dir_name):
    os.mkdir(dir_name)
    print(f"Directory '{dir_name}' created successfully.")
else:
    print(f"Directory '{dir_name}' already exists.")
