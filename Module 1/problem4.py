#Write a python program to print the contents of a directory using the os module. 
#Search online for the function which does that.  

import os

# Directory path jiska content print karna hai
# '.' ka matlab current working directory
# Jo tum dhundha chahte jo jaise koi v folder
directory_path = '/'

# os.listdir() se directory ke contents milte hain
try:
    contents = os.listdir(directory_path)
    print(f"Contents of '{directory_path}' directory:")
    for item in contents:
        print(item)
except FileNotFoundError:
    print("Directory not found. Path check karo bhai!")
except PermissionError:
    print("Permission denied. Is folder ko access karne ka right nahi hai.")
