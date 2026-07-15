# =============================================================
# MODULE 02 — Variables & Data Types  (~1.5 hours)
# =============================================================
# Topics: int, float, str, bool, None, type(), naming rules

# -------  CONCEPTS  -------

# Variables store data. No declaration keyword needed — just assign.
name = "Alice"
age = 30
height = 5.7
is_student = True
score = None        # None means "no value"

# Check type of a variable
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(height))     # <class 'float'>
print(type(is_student)) # <class 'bool'>
print(type(score))      # <class 'NoneType'>

# Naming rules:
#   - start with a letter or underscore
#   - no spaces (use snake_case: my_variable)
#   - case-sensitive: Name != name
#   - can't use keywords: if, for, while, etc.

# Multiple assignment
x = y = z = 0           # all three point to 0
a, b, c = 1, 2, 3       # unpacking

print(a, b, c)

# Reassignment — variables can change type
value = 10
print(value, type(value))
value = "ten"
print(value, type(value))

# Integers
big = 1_000_000         # underscores for readability
print(big)

# Floats
pi = 3.14159
scientific = 1.5e3      # 1500.0
print(scientific)

# Booleans — True / False (capital T and F)
is_raining = False
print(is_raining)
print(True + 1)         # True == 1, False == 0 in Python

# f-strings — the modern way to embed variables in strings
greeting = f"My name is {name} and I am {age} years old."
print(greeting)

# type conversion (will cover more in Module 05)
print(int(3.9))         # 3 (truncates, doesn't round)
print(float(7))         # 7.0
print(str(42))          # "42"
print(bool(0))          # False
print(bool("hello"))    # True

# -------  PRACTICE QUESTIONS  -------

# Q1. Create variables for your full name, birth year, and height in meters.
#     Print each with a descriptive label using an f-string.
# --- your code here ---


# Q2. Swap the values of two variables a=10 and b=20 WITHOUT using a third variable.
#     Print a and b before and after swapping.
# --- your code here ---


# Q3. What is the type of each of these? Predict first, then check with type():
#     100      3.0      "3"      True      None      1 + 2.0
# --- your code here ---


# Q4. Create a variable total = 100. Then create percentage = total / 4.
#     What is the type of percentage? Print it.
# --- your code here ---


# Q5. Python allows: x = 5; y = x; x = 10
#     What does print(y) output? Why? Try it and explain.
# --- your code here ---


# Q6. Assign three variables in one line: city, country, population
#     with values "Berlin", "Germany", 3_700_000
#     Print them using one f-string.
# --- your code here ---


# Q7. Which of these variable names are INVALID and why?
#     2fast   my-var   _private   for   MyVar   hello world
# --- your answer as comments ---


# Q8. Create a bool variable is_sunny = True.
#     Print "Go outside!" if True (just check manually for now — no if yet).
#     What does int(is_sunny) return?
# --- your code here ---


# Q9. What is the result of:  type(type(42)) ?
#     Guess, then try it.
# --- your code here ---


# Q10. Create variables for the sides of a rectangle (length=8, width=5).
#      Calculate and print area and perimeter using f-strings.
#      Expected output:
#        Area: 40
#        Perimeter: 26
# --- your code here ---


# Q11. What happens when you do: print(1_0_0_0)?  Is it valid?
# --- your answer + code ---


# Q12. Assign: a, b = b, a  — what is the Python mechanism called?
#      Use this to swap x=7, y=99 and print both.
# --- your code here ---


# Q13. Create a variable called nothing and assign None to it.
#      Print its value and its type.
#      Then check: is nothing == None ?  Print the result.
# --- your code here ---


# Q14. Use type() to check — what type is the result of: 5 / 2 ?
#      And what type is the result of: 5 // 2 ?
#      Why are they different? Write your explanation as a comment.
# --- your code here ---


# Q15. Booleans behave like numbers in Python.
#      Without running it first, predict the output of:
#          print(True + True + False + True)
#      Then verify with code and explain the result in a comment.
# --- your code here ---


# Q16. Chained assignment: a = b = c = 42
#      After running this, change b = 99.
#      What are the values of a, b, and c now? Print them and explain.
# --- your code here ---


# Q17. Use an f-string to produce this output (no special formatting needed):
#      "My favourite number is 3.14159 and it is a float."
#      Store 3.14159 in a variable called pi and use it in the f-string.
# --- your code here ---


# Q18. What happens when you do bool("") vs bool("hello") vs bool(0) vs bool(42)?
#      Predict each result, then verify. Write a one-line explanation in a comment.
# --- your code here ---


# Q19. Create variables: first_name = "Shreyansh", last_name = "Patel", age = 13
#      Print a single line:  Shreyansh Patel is 13 years old.
#      using ONLY an f-string (no +).
# --- your code here ---


# Q20. Which of these are valid Python variable names?
#      _score   99bottles   total$   camelCase   my_age   lambda   Score1
#      For each invalid name, explain the rule it breaks.
#      Then create valid variables for the valid names and assign any value.
# --- your answers as comments, then code for the valid ones ---
