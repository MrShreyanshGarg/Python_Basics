# =============================================================
# MODULE 09 — Tuples & Sets  (~1.5 hours)
# =============================================================
# Topics: tuples (immutable), sets (unique, unordered), set operations

# -------  CONCEPTS  -------

# --- TUPLES ---

# Tuples are immutable ordered sequences
point = (3, 7)
rgb = (255, 128, 0)
single = (42,)          # MUST have trailing comma for single-element tuple
empty_tuple = ()

print(point[0])         # 3
print(len(rgb))         # 3

# Unpacking
x, y = point
print(x, y)

a, b, *rest = (1, 2, 3, 4, 5)
print(a, b, rest)       # 1 2 [3, 4, 5]

# Tuples are faster than lists for iteration and use less memory
# Use tuples for data that shouldn't change: coordinates, RGB, DB rows

# Tuple methods (only 2!)
t = (1, 2, 3, 2, 2)
print(t.count(2))   # 3
print(t.index(3))   # 2

# Can convert between list and tuple
lst = list(t)
back = tuple(lst)

# --- SETS ---

# Sets: unordered, unique elements, no indexing
s = {1, 2, 3, 4, 5}
empty_set = set()       # NOT {} — that's an empty dict!

print(s)                # order not guaranteed

s.add(6)
s.add(3)                # duplicate — ignored
print(s)

s.remove(1)             # raises KeyError if not found
s.discard(99)           # no error if not found
popped = s.pop()        # removes arbitrary element
print(popped)

print(3 in s)           # fast membership test — O(1)

# Set operations
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print(a | b)            # union       — all unique elements
print(a & b)            # intersection — common elements
print(a - b)            # difference  — in a but not b
print(a ^ b)            # symmetric diff — in a or b but not both

print(a.issubset({1, 2, 3, 4, 5, 6}))   # True
print(a.issuperset({1, 2}))              # True
print(a.isdisjoint({7, 8, 9}))           # True — no overlap

# Frozenset — immutable set (can be used as dict key)
fs = frozenset([1, 2, 3])
print(fs)

# -------  PRACTICE QUESTIONS  -------

# --- TUPLE questions ---

# Q1. Create a tuple representing a student record: (name, age, gpa)
#     Unpack it and print each field with a label.
student = ("Alice", 20, 3.85)
# --- your code here ---


# Q2. Swap the values of two variables using tuple unpacking (one line).
x, y = 10, 20
# --- your code here ---


# Q3. Create a list of coordinate tuples and find the one farthest from origin.
#     points = [(1,2), (3,4), (0,5), (2,1)]
#     Distance from origin = sqrt(x**2 + y**2)
import math
points = [(1, 2), (3, 4), (0, 5), (2, 1)]
# --- your code here ---


# Q4. What happens when you try to modify a tuple?
#     t = (1, 2, 3); t[0] = 99
#     Write the code, run it, and explain the error as a comment.
# --- your code + comment ---


# Q5. Count how many times the value 'a' appears in:
#     data = ('a', 'b', 'a', 'c', 'a', 'd')
data = ('a', 'b', 'a', 'c', 'a', 'd')
# --- your code here ---


# Q6. Unpack the tuple (1, 2, 3, 4, 5) so that:
#     first = 1, last = 5, middle = (2, 3, 4)
t = (1, 2, 3, 4, 5)
# --- your code here ---


# --- SET questions ---

# Q7. Given two lists of students who passed different exams,
#     find: students who passed both, only exam1, only exam2, and either.
exam1 = ["Alice", "Bob", "Charlie", "Diana"]
exam2 = ["Bob", "Diana", "Eve", "Frank"]
# --- your code here ---


# Q8. Remove all duplicates from a list while preserving order.
#     Hint: use a set to track seen elements.
data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
# --- your code here ---


# Q9. Check if two strings are anagrams of each other.
#     (same letters, possibly different order)
#     Hint: convert to sets? Does that work? Why or why not?
#     (think about repeated letters — what should you use instead?)
s1 = "listen"
s2 = "silent"
# --- your code here ---


# Q10. How many unique words are in this sentence?
sentence = "to be or not to be that is the question to be answered"
# --- your code here ---


# Q11. Given a list of numbers, use a set to find and print any duplicates.
nums = [1, 2, 3, 2, 4, 5, 3, 6, 1]
# --- your code here ---


# Q12. Can a set contain a list as an element? Try it and explain why/why not.
#      What CAN you put in a set? (think: what types are hashable?)
# --- your code + comment ---


# Q13. Create an empty set (not an empty dict) and add the numbers 1–10.
#      Then remove all even numbers. Print the result.
# --- your code here ---


# Q14. Create a frozenset of your three favourite colours.
#      Try to add a new colour to it — what happens? Explain in a comment.
#      Then use the frozenset as a KEY in a dictionary (sets can't do this!).
# --- your code here ---


# --- MINI-CONCEPT: set comprehension (preview) ---
# A comprehension is a compact way to build a collection from a loop.
# Set comprehension syntax:
#   {expression for variable in iterable}
# Example:
#   {x ** 2 for x in range(1, 6)}   → {1, 4, 9, 16, 25}
# Because it builds a set, duplicates are removed automatically.
# You will learn comprehensions in full in Module 16.

# Q15. Use a SET COMPREHENSION to build a set of all perfect squares
#      from 1 to 100 (i.e. {1, 4, 9, 16, ..., 100}).
#      Print the set sorted.
# --- your code here ---


# Q16. Tuples can be used as dictionary keys because they are immutable.
#      Build a dict that maps (row, col) tuples to a value — like a tiny
#      chessboard.  Store the string "Knight" at position (1, 0) and
#      "Bishop" at (2, 5), then look both up by their coordinate keys.
# --- your code here ---


# Q17. Python has a namedtuple in the collections module that lets you
#      give names to tuple positions — like a lightweight class.
#      from collections import namedtuple
#      Create a namedtuple called Point with fields x and y.
#      Make two points: p1 = Point(3, 4) and p2 = Point(0, 0).
#      Print p1.x, p1.y, and the distance from p1 to p2.
from collections import namedtuple
# --- your code here ---


# Q18. REAL-WORLD SET USE CASE — social network mutual friends.
#      Given two users and their friend lists, find:
#      a) Friends they have in common
#      b) Friends of user1 that user2 doesn't know
#      c) The total unique friend pool across both users
user1_friends = {"Alice", "Bob", "Charlie", "Diana", "Eve"}
user2_friends = {"Charlie", "Diana", "Frank", "Grace", "Alice"}
# --- your code here ---


# --- MINI-CONCEPT: def (function definition, preview) ---
# A function is a named, reusable block of code.
# Syntax:
#   def function_name(parameter1, parameter2):
#       # indented body
#       return result
# Example:
#   def double(n):
#       return n * 2
#   print(double(5))   # 10
# You will learn functions fully in Module 11.

# Q19. REAL-WORLD SET USE CASE — spam filter.
#      You have a set of banned words.  Write a function
#      contains_spam(message, banned) that returns True if ANY word
#      in the message appears in the banned set (case-insensitive).
#      Test it on a clean message and a spammy one.
#      Hint: use def — see the mini-concept above.
banned_words = {"free", "winner", "click", "prize", "congratulations"}
# --- your code here ---


# Q20. CHALLENGE — given a list of exam scores, use a combination of
#      tuples, sets, and frozensets to:
#      a) Remove duplicate scores using a set
#      b) Store the unique scores as a frozenset called unique_scores
#      c) Create a tuple of those scores sorted from highest to lowest
#      d) Print a summary: total students, unique score count, top score
scores = [88, 92, 75, 88, 95, 75, 100, 92, 88, 60, 75, 100]
# --- your code here ---
