file = open("demo.txt", "w")
file.write("hello world demo file \n")
file.write("second line of the file")

# file  = open("demo.txt", "r")
# print(file.read())
# file.close()

with open("demo.txt", "r") as file:
    for line in file:
        print(line.strip())

import os

if os.path.exists("demo.txt"):
    os.remove("demo.txt")
    print("successfully deleted")