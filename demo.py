# print("hello world")
# print('hello world')
# print("*" * 10)
# price = 10
# price = 20
# rating = 4.0
# name = 'dinesh'
# isPush = True
#
# name = input('Enter your name: ')
# age = input('Enter your age: ')
# isNewPatient = input('is a new patient? ')
#
# name = input('Enter your name: ')
# favoriteColor = input('what is your favorite color? ')
#
# print(name + "'s favorite color is " + favoriteColor)
#
# para = input("""1. Perfectionism
#
# "At times, I tend to spend too much time perfecting details. I realized this can affect timelines, so I’ve started setting time limits for reviews and focusing on impact rather than perfection."
#
# 2. Difficulty Delegating
#
# "Earlier, I preferred doing everything myself to ensure quality, but I realized that effective teamwork involves trust. I started mentoring juniors and gradually learned how to delegate while still maintaining oversight."
#
# 3. Public Speaking / Presentations
#
# "I wasn’t very confident in presenting to large groups. To improve, I started volunteering for sprint demos and internal knowledge-sharing sessions, which has significantly improved my confidence."
#
# 4. Taking on Too Much Responsibility
#
# "I naturally take ownership of multiple tasks, sometimes more than I should. Now I prioritize better and communicate clearly if I need support or have bandwidth limitations."
#
# 5. Saying ‘No’
#
# "I used to hesitate in saying no to additional work, even when I had a full workload. I’ve now learned to evaluate priority and negotiate deadlines instead of accepting everything immediately."
#
# 6. Overthinking / Analysis Paralysis
#
# "I tend to deeply analyze problems, which is useful but can slow decision-making. I’m working on balancing analysis with timely execution by setting decision checkpoints.""")
#
# print(para)

# birthYear = input("Enter your birth year: ")
# age = 2025 - int(birthYear)
# print(age)

# out = input("hi "
#             "this is"
#             " the email "
#             " format")
# print(out)

# first = 'John'
# last = 'Cena'
# # John [Cena] is a coder
# # message = f'{first} [{last}] is a coder'
# message = '{} [{}] is a coder'.format(first, last)
# print(message)
#
# course = 'python course'
# print("length of string : " + str(len(course)))

# course = 'pyThoN CouRse'
# print("upper case is : " + course.upper() + "lower case is : " + course.lower())
# print("find the first index of char: " + str(course.find('o')))
# print("replace: " + course.replace('pyThoN CouRse', 'Python Course'))
# course = course.replace('pyThoN CouRse', 'Python Course')
# print("Python" in course)
#
# print(course.title())
#
# print(10/3)
# print(10//3)
# print(10**3)
# print(round(2.6))
# print(abs(-2.7))
#
# import math
# print(math.ceil(2.1))
# print(math.floor(2.9))
# print(int(math.sqrt(16)))
# print(math.exp(4))
# print(math.factorial(4))

# isCold = False
#
# if isCold:
#     print("weather is cold")
#     print("wear sweater")
# else:
#     print("weather is hot")
#     print("drink water")

# price = 1213
# isGoodCredit = True
#
# if not price>100000 and not isGoodCredit:
#     print(1)
# elif price>10000 and isGoodCredit:
#     print(2)
# else:
#     print(3)

# user_input_str = bool(input("Enter 'True' or 'False': "))
#
# if user_input_str:
#     is_active = True
#     print("trueeee")
# elif user_input_str:
#     is_active = False
#     print("falseeee")
# else:
#     print("Invalid input. Please enter 'True' or 'False'.")
#     is_active = None # Or handle the error as needed
#
#     # This treats any non-empty string as True, and an empty string as False
#     # It does NOT specifically check for "True" or "False" as text.

# user_choice = bool(input("Do you want to proceed? (Type anything for True, leave empty for False): "))
# # empty input considered as false. otherwise considered as true. doesn't get True or False as boolean
# if user_choice:
#         print("Proceeding...")
# else:
#         print("Cancelling...")

# i=5
# while i>0:
#     print("hello")
#     i -= 1
#
#
# guessCnt = 0
# guessLimit = 3
# secretNumber = 5
#
# while guessLimit>guessCnt:
#     guess = int(input("Guess : "))
#     if guess == secretNumber:
#         print("Hey! you won")
#         break
#     else:
#         print("wrong try again you have " + str(guessLimit-guessCnt-1) + " more chance")
#     guessCnt += 1
#
# if guessLimit <= guessCnt:
#     print("you failed to guess and your chances are over")

# n = int(input("Enter size : "))
# cnt = 1

# while n>0:
#     print("*" * cnt)
#     cnt += 1
#     n -= 1

# while n>0:
#     guess = int(input(f"Guess number to skip loop. You have {n} chances "))
#     if guess == 3:
#         continue
#     elif guess == -1:
#         break
#     n -= 1

# for i in ["python", "java", "c++"]:
#     print(i)

# for i in range(5, 10):
#     print(i)

# for i in range(5, 10, 2):
#     print(i)

# list = [1, "s", 'a']

# for i in range(len(list)):
#     print(list[i])

# for i in range(10):
#     for j in range(i):
#         print("*", end = "")
#     print("")

# numbers = [5,2,2,3,6,5]

# for i in range(len(numbers)):
#     print("*" * numbers[i])

# for xCount in numbers:
#     output = ""
#     for count in range(xCount):
#         output += '*'
#     print(output)

# numbers = [5,2,2,3,6,5]
# numbers[0] = 1
# print(numbers)

# matrix = [[1,2,3,4], [2,3,4,5,6], [6,4,3,7]]
#
# for row in matrix:
#     for col in row:
#         print(col)

numbers = [5,2,2,3,6,5]

# numbers.append(1)
# numbers.insert(1, 10)
# numbers.remove(6)
# numbers.clear()
# numbers.pop()
# print(numbers.index(6))
# print(1 in numbers)
# print(numbers.count(5))
# # numbers.sort()
# numbers.reverse()
# print(numbers)
# numbers.sort(reverse=True)
# numbers2 = numbers.copy()
# print(numbers2)
#
# remove duplicates
# numbers = [1, 2, 3, 2, 4, 3, 5]
#
# # method 1:
# i = 0

# while i < len(numbers):
#     j = i + 1
#     while j < len(numbers):
#         if numbers[i] == numbers[j]:
#             print(f"removed: {numbers[j]}")
#             numbers.pop(j)
#         else:
#             j += 1
#     i += 1
#
# print(numbers)

# method 2:
# distincts = list(set(numbers))
# print(distints)

# method 3:
# distincts = []
# for num in numbers:
#     if num not in distincts:
#         distincts.append(num)
#
# print(distincts)

# tuples - immutable lists of items
tuples = (1,2,3,4,4,5,6)
#
# print(tuples.index(4))
#
# # Unpacking
# lists = [1,2,3,4,5]
# a,b = lists[0], lists[1]
# # a,b,c,d,e = lists
# print(a)

# dictionary
# dist = {
#     "name" : "Dinesh",
#     "age" : 24,
#     "isVerified" : True
# }

# print(dist["name"])
# # print(dist["birth"])  #KeyError - coz not exist
# print(dist.get("name"))
# print(dist.get("birth")) # prints None
# print(dist.get("birth", "oct 12 2001")) # prints "oct 12 2001" even if doesn't exist but doesn't change in dist
# print(dist)
# dist["birth"] = "12 oct 2001" # adds key value to dictionary
# print(dist)

# dailMappings = {
#     "1" : "one",
#     "2" : "two",
#     "3" : "three",
#     "4" : "four"
# }
# dailMappings.update()
# print(dailMappings)
#
# phone = input("Enter the number : ")
#
# output = ""
# for num in phone:
#     output += dailMappings.get(num, "!!") + " "
# # dailMappings.get(num, "!!") # get or default
# print(output)


# def greet(firstName, lastName):
#     print(f"hi {firstName} {lastName} :)")
#     print("How are you")

# greet("john", "cena") #positional argument
# greet(lastName="madan", firstName="gowri") #keyword argument

# def greet(firstName, lastName):
#     return f"hi {firstName} {lastName} :)"
#
# print(greet("aaron", "finch"))

# def greet(firstName, lastName):
#      print(f"hi {firstName} {lastName} :)")
# # By default python returns None
# print(greet("aaron", "finch"))

# try:
#     print(100/0)
# # except ArithmeticError:
# #     print("Arithmetic Error")
# # except ZeroDivisionError:
# #     print("Cannot divide by 0")
# # except ValueError:
# #     print("Invalid")
# finally:
#     print("finally always prints")

# Object Oriented Programming:

# class Student:
#     name = ""
#     age = -1
#     standard = -1
#
#     def __init__(self, name, age, standard, height, weight):
#         self.name = name
#         self.age = age
#         self.standard = standard
#         self.height = height
#         self.weight = weight
#
#     def who(self):
#         print(f"i am {self.name}")

# student1 = Student()
# student1.name = "Dinesh"
# student1.age = 24
#
# student2 = Student()
# student2.name = "Dana"
# student2.age = 22
#
# print("Student name is " + student1.name + " and his/her age is " + str(student1.age))
# print("Student name is " + student2.name + " and his/her age is " + str(student2.age))

# student3 = Student("ari", 23, 12, 173, 68)
# student3.name = "ari"
# student3.age = 23
# student3.standard = 12
# student3.height = 173
# student3.weight = 68

# print("The student name is " + student3.name + ", his/her age is " + str(student3.age) + ", his/her height is "+ str(student3.height) + ", and his/her weight is " + str(student3.weight) + " kg")
# student3.who()

#Inheritance
# class Animal:
#     def walk(self):
#         print("walking...")
#
# class Dog(Animal):
#     def bark(self):
#         print("Barking...")
#
# class Cat(Animal):
#     def purr(self):
#         print("Purring...")
#
# animal = Animal()
# animal.walk()
# print()
#
# dog1 = Dog()
# dog1.bark()
# dog1.walk()
# print()
#
# cat1 = Cat()
# cat1.purr()
# cat1.walk()

# l1 = [1,2,3,4,4,4,332332,3,23,2,332,4343,43,43]
# print("maximum number in the list is: " + str(max(l1)))
# print("minimum number in the list is: " + str(min(l1)))
# print(sorted(l1))
#
# def findMax(list):
#     maxi = -10 ** 18
#     for i in list:
#         if i > maxi:
#             maxi = i
#     return maxi
#
# lists = [1,2,3,4,5,5,2,7,8,4,3,6,7]
# print(findMax(lists))
#
# list1 = [23123,33233,3,43,4,543,545,454543,5,45,345,43,54,35,34]
# print(findMax(list1))

# strip(): Removes leading and trailing whitespace characters (spaces, tabs, newlines).
# my_string = "   Hello, World!   "
# clean_string = my_string.strip()
# print(clean_string)
# # Output: "Hello, World!"
#
#
# # lstrip(): Removes only leading whitespace characters.
# my_string = "   Hello, World!   "
# clean_string = my_string.lstrip()
# print(clean_string)
# # Output: "Hello, World!   "
#
#
# # rstrip(): Removes only trailing whitespace characters.
# my_string = "   Hello, World!   "
# clean_string = my_string.rstrip()
# print(clean_string)
# Output: "   Hello, World!"
#
# text = "Hello, world! Welcome to Python."
#
# # Find the index of "world"
# index1 = text.find("world")
# print(f"Index of 'world': {index1}")
#
# # Find the index of "Python" starting from index 15
# index2 = text.find("Python", 15)
# print(f"Index of 'Python' (from index 15): {index2}")
#
# # Attempt to find a non-existent substring
# index3 = text.find("Java")
# print(f"Index of 'Java': {index3}")
#
# # Find within a specific range
# index4 = text.find("o", 5, 15)
# print(f"Index of 'o' between index 5 and 15: {index4}")

# list = [1,2,3,4,5]
# list.append(2)
# list.insert(1, 12)
# print(list)
# list.remove(12)
# print(list)
# list.pop(2)
# print(list[::-1])


# s = """Paragraphs are, are the are is was the was are are not are."""

# target = "are"

# # cnt = 0

# # sList = st1.split(" ")

# # for i in sList:
# #     if i == "are":
# #         cnt += 1

# # print(st1.count("are"))


# #change all occurance of target to "is"
# i = 0
# j = len(target)

# while j<len(s):
#     if s[i:j] == target:
#         s = s[:i] + "is" + s[j:]
#     j += 1
#     i += 1

# print(s)


# # change 5th target occurrance to "is"
# nth = 5

# i = 0
# j = len(target)
# cnt = 0

# while j<len(s):
#     if s[i:j] == target:
#         cnt += 1

#     if cnt == nth:
#         s = s[:i] + "is" + s[j:]
#         print(s)
#         break
#     i += 1
#     j += 1

# Convert Lowercase to Uppercase and Vice Versa
# input = "PyThOn"
# list = []

# for i in input:
#     if ord(i) > 91:
#         list.append(chr(ord(i)-ord("a")+65))
#     else:
#         list.append(chr(ord(i)-ord("A")+97))

# print("".join(list))


# Count Occurrences of Each Character

# input = "banana"
# map = {}

# for i in input:
#     map[i] = map.get(i, 0) + 1

# for i in map.keys():
#     print(i + ": " + str(map[i]), end = ", ")


# Remove All Spaces

# input = "a b c d"
# print(input.replace(" ", ""))
# for i in input:
#     if i != " ":
#         print(i, end = "")


# Remove Duplicate Characters

# input = "programming"
# # print(set(list(input)))
# uniqueSet = []

# for i in input:
#     if i not in uniqueSet:
#         uniqueSet.append(i)

# print("".join(uniqueSet))


# Remove All Digits from a String

# input = "a1b2c3d4"
#
# for i in input:
#     if i.isalpha():
#         print(i, end="")


s = """he he he was it he he  Write Python 3 code in this online editor and run it."""
# print(s.find("was"))
# target = "he"

# stArr = s.split(" ")
# cnt = 0
# nth = 3

# for i in range(len(stArr)):
#     if stArr[i] == target:
#         cnt+=1
#         if cnt == nth:
#             stArr[i] = "is"

# print(" ".join(stArr))

# print(s.count(target))
# s = s.replace(target, "she")

# i = 0
# j = len(target)
# cnt = 0
# nth = 4

# while j<len(s):
#     if s[i:j] == target:
#         cnt += 1
#         # s = s[:i] + "it" + s[j:] # replace all

#     if cnt == nth:
#         s = s[:i] + "she" + s[j:] # replace nth

#     i += 1
#     j += 1

# print(cnt)

# print(s)
