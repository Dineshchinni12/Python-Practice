file = open("random.txt", "a")
file.write("hello world demo file \n")
file.write("second line of the file")

file = open("random.txt", "r")
print(file.read())
# file  = open("demo.txt", "r")
# print(file.read())
# file.close()

# with open("demo.txt", "r") as file:
#     for line in file:
#         print(line.strip())
#
import os
#
if os.path.exists("demo.txt"):
   os.remove("random.txt")
print("successfully deleted")