#Reverse a String
from itertools import count
from typing import List, Any

# s1 = "hi, how are you"

#method 1
# ans = ""
#
# for i in reversed(s1):
#     ans += i
#
# print(ans)

#method 2
# n = len(s1)-1
# ans = ""
#
# while n>=0:
#     ans += s1[n]
#     n -= 1
#
# print(ans)

# #method 3
# print("".join(reversed(s1)))
#
# #method 4
# print(s1[::-1])


# Check if a String is Palindrome
# s1 = "racecar"
# i = 0
# j = len(s1)-1
#
# isPalindrome = True
#
# while i<j:
#     if s1[i] != s1[j]:
#         isPalindrome = False
#         break
#     i += 1
#     j -= 1
#
# print(isPalindrome)

# Count vowels and consonants
# s1 = "car has engine" # 5 7
#
# vowels = 0
# consonants = 0
#
# for i in s1:
#     i = i.lower()
#     if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
#         vowels += 1
#     elif i.isalpha():
#         consonants += 1
#
# print(vowels)
# print(consonants)


# Remove Whitespaces
s1 = "hi, how are you"

#method 1
#
# ans = ""
#
# for i in s1:
#     if i != " ":
#         ans += i
#
# print(ans)

# #method 2
#
# print(s1.replace(' ', ""))


# Find the frequency of the characters in the string

#method 1

# s1 = """6. Find the Frequency of Characters
#
# Description: Print how many times each character appears in the string.
#
# 7. Check if Two Strings are Anagrams
#
# Description: Two strings are anagrams if they have the same characters in the same frequency (e.g., listen and silent).
#
# 8. Remove Duplicate Characters
#
# Description: Remove all duplicate characters, keeping only the first occurrence."""
#
# s2 = ""
#
# for i in s1:
#     i = i.lower()
#     if i not in s2 and i.isalpha():
#         s2 += i
#
# print(s2)
#
# for i in s2:
#     print(i + " " + str(s1.count(i)))

# method 2
# s1 = "abbccc"
# map = {}
#
# for i in s1:
#     if i in map:
#         map[i] += 1
#     else:
#         map[i] = 1
#
# print(map)


# Check if Two Strings are Anagrams

s1 = "ardsc"
s2 = "crdsa"

# method 1
#
# if len(s1) != len(s2):
#     print("not an anagram")
# else:
#     s1 = sorted(s1)
#     s2 = sorted(s2)
#     if s1 == s2:
#         print("anagram")
#     else:
#         print("not an anagram")

# method 2
#
# if len(s1) != len(s2):
#     print("not an anagram")
# else:
#     map1 = {}
#     map2 = {}
#
#     isAnagram = True
#
#     for i in range(len(s1)):
#         ch1 = s1[i]
#         ch2 = s2[i]
#
#         if ch1 in map1:
#             map1[ch1] += 1
#         else:
#             map1[ch1] = 1
#
#         if ch2 in map2:
#             map2[ch2] += 1
#         else:
#             map2[ch2] = 1
#
#     for i in map1.keys():
#         if i not in map2 or map1[i] != map2[i]:
#             isAnagram = False
#             break
#
#     if isAnagram:
#         print("anagram")
#     else:
#         print("not an anagram")

# method 3
# if len(s1) != len(s2):
#     print("not an anagram")
# else:
#     map = {}
#     isAnagram = True
#
#     for i in s1:
#         map[i] = map.get(i, 0) +1
#
#     for i in s2:
#         if i not in map or map[i] == 0:
#             isAnagram = False
#             break
#         map[i] -= 1
#
#     print("anagram " if isAnagram else "not an anagram")

# Permutation of the string
#


# def permutations( s1):
#         if len(s1) == 1:
#             return [s1[:]]
#
#         ans = []
#
#         for i in range(len(s1)):
#             popped = s1[i]
#
#             perm = permutations(s1[:i] + s1[i + 1:])
#
#             for p in perm:
#                 ans.append(p + popped)
#
#         return ans
#
# def checkInclusion( s1: str, s2: str) -> bool:
#         perm = permutations(s1)
#         found = False
#
#         for i in perm:
#             if i in s2:
#                 found = True
#                 break
#
#         return found
#
#
# # st = "hie"
# # st = st + "he"
# print(checkInclusion("ab", "eidboaoo"))


# Reverse Only Letters

# s1  = "a-bC-dEf-ghI-13 j"
# s2 = ""
#
# n = len(s1) - 1
#
# for i in range(len(s1)):
#     if s1[i].isalpha():
#         while n>=0 and not s1[n].isalpha():
#            n -= 1
#         print(s1[n], end="")
#         n -= 1
#     else:
#         print(s1[i], end="")



# Check if Two Strings Become Equal After Backspaces

# s1 = "ab#23#c"
# s2 = "ad#23#c#c"
#
# n1 = len(s1)-1
# n2 = len(s2)-1
#
# isEqual = True
#
# while n1>=0 and n2>=0:
#     if s1[n1] != '#' and s2[n2] != '#':
#         if s1[n1] != s2[n2]:
#             isEqual = False
#             break
#         n1 -= 1
#         n2 -= 1
#     elif s1[n1] == '#':
#         n1 -= 2
#     else:
#         n2 -= 2
#
# print(isEqual)


# Find the First Non-Repeating Character
#
# s = "1abc1ddee"

# method 1
# map = {}
# c = '-1'
#
# for i in s:
#     if map.get(i) is None:
#         map[i] = 1
#     else:
#         map[i] += 1
#
# for i in s:
#     if map.get(i) == 1:
#         c = i
#         break
#
# print(c)

# method 2
# from collections import Counter
#
# s = "1abc1ddee"
# freq = Counter(s)
#
# # for - else
# for ch in s:
#     if freq[ch] == 1:
#         print(ch)
#         break
# else:
#     print('-1')


# Count Number of Substrings That Start and End With the Same Character

# s = "abcab"
# cnt = 0
#
# for i in range(len(s)):
#     print("i " + str(i))
#     for j in range(i, len(s)):
#         print("j " + str(j))
#         if s[i] == s[j]:
#             cnt += 1
#
# print(cnt)


# String compression

# s = "aaabbsc"
#
# cnt = 1 if len(s)>0 else 0
# ans = s[0] if len(s)>0 else ""
#
# for i in range(1, len(s)):
#     if s[i] == s[i-1]:
#         cnt += 1
#     else:
#         ans += str(cnt) + s[i]
#         cnt = 1
#
# print((ans + str(cnt)) if cnt>0 else ans)



# String compression without using extra space

# s = "aaabbsssccvv"
#
# cnt = 1 if len(s)>0 else 0
#
# i = 1
# while i<len(s):
#     if s[i] == s[i-1]:
#         cnt += 1
#         s = s[:i] + s[i+1:]
#     else:
#         s = s[:i] + str(cnt) + s[i:]
#         i += 2
#         cnt = 1
#
# s = s+str(cnt) if cnt>0 else s
# print(s)

# Check if String Can Become Palindrome by Removing At Most One Character

# s = "abca"
# isPalindrome = False
#
# def checkPalindrome(s):
#     i = 0
#     j = len(s)-1
#
#     while i<j:
#         if s[i] != s[j]:
#             return False
#         i+=1
#         j-=1
#
#     print(s)
#     return True
#
#
# if checkPalindrome(s[:-1]):
#     print("Given string is a palindrome")
# else:
#     for i in range(len(s)):
#         if checkPalindrome(s[:i] + s[i+1:]):
#             print("Given string is a palindrome")
#             break
#     else:
#         print("Given string is not a palindrome")


# Longest Common Prefix (But with Edge Cases)

# method 1
# list = ["flower","flow","flight"]
# list.sort()
# n = len(list)
# s1 = list[0]
# s2 = list[n-1]
#
# ans = ""
#
# for i in range(min(len(s1), len(s2))):
#     if s1[i] == s2[i]:
#         ans += s1[i]
#     else:
#         break
#
# print(ans)

# method 2
# strs = ["flower","flow","flight"]
#
# ans = strs[0]
#
# for i in range(1, len(strs)):
#     s = strs[i]
#
#     for j in range(min(len(ans), len(s))):
#         if ans[j] != s[j]:
#             ans = ans[:j]
#             break
#     else:
#         if len(s) < len(ans):
#             ans = s
#
# print(ans)


# Check Balanced Parentheses with All Bracket Types

# s = "([])"
#
# stack = []
#
# for s in s:
#     if s == "(" or s == "{" or s == "[":
#         stack.append(s)
#     popI = stack[len(stack)-1]
#     if popI == "(" and s == ")" or popI == "{" and s == "}" or popI == "[" and s == "]":
#         stack.pop()
#
# print("balanced" if len(stack) == 0 else "not balanced")



# Check if Two Strings are Rotations of Each Other
# s1 = "bceda"
# s2 = "abced"
#
# s1 = s1 + s1
#
# print(True if s1.find(s2) != -1 else False)


# Rearranging String is Possible or not? So No Two Adjacent Characters Are Same
# s = "aabbbc"
#
# map = {}
#
# for i in s:
#     map[i] = map.get(i, 0)+1
#
# maxFreq = 0
#
# for i in map:
#     maxFreq = max(maxFreq, map[i])
#
# print(maxFreq)
# print("Possible" if (maxFreq)<=((len(s)+1)/2) else "Not possible")

# Rearrange String So No Two Adjacent Characters Are Same
#

s = "aabsdsdsdsca"

map = {}

maxFreq = 0
maxChar = ""

for i in s:
    map[i] = map.get(i, 0)+1
    if map[i]>maxFreq:
        maxFreq = map[i]
        maxChar = i


maxiFreq = maxFreq
ans = ""
map.pop(maxChar)

for i in map:
    for j in range(map[i]):
        if maxFreq>0:
            ans += maxChar
            maxFreq -= 1
        ans += i

if maxFreq == 1:
    ans += maxChar

print(ans if (maxiFreq)<=((len(s)+1)/2) else "Not possible")