# =============================================================
# MODULE 05 — User Input & Type Conversion  (~1 hour)
# =============================================================
# Topics: input(), type casting, common errors with types

# -------  CONCEPTS  -------

# input() always returns a STRING
# name = input("Enter your name: ")
# print(f"Hello, {name}!")

# Type conversion functions
print(int("42"))        # 42
print(float("3.14"))    # 3.14
print(str(100))         # "100"
print(bool(0))          # False
print(bool(""))         # False  — empty string is falsy
print(bool("hello"))    # True

# Falsy values in Python: 0, 0.0, "", [], {}, (), None, False
# Everything else is truthy

# int() truncates — it does NOT round
print(int(3.9))         # 3
print(int(-3.9))        # -3  (towards zero, not floor!)

# Common pattern: get a number from the user
# age = int(input("Enter your age: "))
# print(f"Next year you'll be {age + 1}")

# What happens with invalid input?
# int("hello")  → ValueError: invalid literal for int() with base 10

# Chaining conversions
text_num = "  42  "
num = int(text_num.strip())   # strip whitespace, then convert
print(num + 8)                # 50

# Checking before converting
value = "123"
print(value.isdigit())   # True — safe to int()
value2 = "12.5"
print(value2.isdigit())  # False — use float() for decimals

# ord() and chr() — characters to/from ASCII codes
print(ord('A'))   # 65
print(chr(65))    # A
print(ord('a'))   # 97

# -------  SIMULATED INPUT EXERCISES  -------
# (We simulate input by assigning variables so you can run without typing)

# Example: simulate asking for two numbers and adding them
simulated_a = "15"
simulated_b = "27"
result = int(simulated_a) + int(simulated_b)
print(f"Sum: {result}")

# -------  PRACTICE QUESTIONS  -------

# Q1. Simulate: user enters their name and birth year.
#     Print: "Hi Alice! You are approximately 25 years old."
#     (use 2025 as the current year)
name_input = "Alice"
birth_year_input = "2000"
# --- your code here ---


# Q2. Simulate: user enters radius as a string "6.5".
#     Calculate and print the circle's area to 2 decimal places.
import math
radius_input = "6.5"
# --- your code here ---


# Q3. What does bool("False") return? Why is this surprising?
#     What does bool("") return? Explain the difference.
# --- your answer as comments ---


# Q4. Convert the integer 65 to its ASCII character. Then convert 'z' to its
#     ASCII number. Print both.
# --- your code here ---


# Q5. Simulate: user enters a temperature in Fahrenheit ("98.6").
#     Convert to Celsius and print to 1 decimal place.
#     Formula: C = (F - 32) * 5/9
temp_f_input = "98.6"
# --- your code here ---


# --- MINI-CONCEPT: for loops (preview) ---
# A for loop repeats a block of code once for each item in a sequence.
# Syntax:
#   for variable in sequence:
#       # indented body — runs once per item
# Example:
#   parts = ["10", "20", "30"]
#   for p in parts:
#       print(int(p))      # prints 10, then 20, then 30
# You will study loops fully in Module 07.  Questions Q6, Q14, Q17, and
# Q20 below need a loop to process each element in a list.

# Q6. Simulate: user enters a comma-separated list of numbers "10,20,30,40,50".
#     Calculate and print their average.
#     Hint: split on "," to get a list of strings, then loop to convert each
#     to a number and accumulate the total.
numbers_input = "10,20,30,40,50"
# --- your code here ---


# Q7. Write code that takes a string representation of a float "3.99"
#     and adds it to an integer 1. Print the result and its type.
price_input = "3.99"
# --- your code here ---


# Q8. What does int("3.14") do? Does it work? How would you convert "3.14"
#     to the integer 3?  (two different approaches)
# --- your code + comment ---


# --- MINI-CONCEPT: if / elif / else (preview) ---
# A conditional runs different code depending on whether a condition is True.
# Syntax:
#   if condition:
#       # runs when condition is True
#   elif other_condition:
#       # runs when the first was False but this is True
#   else:
#       # runs when none of the above were True
# Comparison operators:  ==  !=  >  <  >=  <=
# Logical operators:  and   or   not
# Example:
#   x = 7
#   if x > 10:
#       print("big")
#   elif x > 5:
#       print("medium")   # this runs
#   else:
#       print("small")
# You will learn conditionals fully in Module 06.  Questions Q9 and Q18
# below need if/elif/else to branch on different values.

# Q9. Given user_input = "yes", convert it to a boolean.
#     Hint: bool() won't give you what you want here.
#     Write logic that returns True for "yes"/"y"/"YES" and False otherwise.
#     Use an if/elif/else — see the mini-concept above.
user_input = "yes"
# --- your code here ---


# Q10. Simulate a simple calculator:
#      a = "25", b = "4", op = "+"
#      Print the result of applying op to a and b as numbers.
#      Handle +, -, *, / cases manually (no if/else yet — just compute all four).
a_input = "25"
b_input = "4"
# --- your code here ---


# Q11. Chain conversions: start with the string "  3.75  " (note the spaces).
#      Strip it, convert to float, then multiply by 4, then convert to int.
#      Print the final result and verify it equals 15.
raw = "  3.75  "
# --- your code here ---


# Q12. bool() edge cases — predict True or False for each, then verify:
#      bool(0), bool(0.0), bool("0"), bool([]), bool(" "), bool(None)
#      Add a one-line comment after each print explaining WHY.
# --- your code here ---


# Q13. Use ord() and chr() to build a secret encoder.
#      Given the message "Hi" (just 2 chars), print the ASCII code of each
#      character, then add 3 to each code and print the shifted character.
#      (This is a Caesar cipher shift of +3!)
message = "Hi"
# --- your code here ---


# Q14. Safe int conversion: you receive a string that might be a valid
#      integer or might not.  Use .isdigit() to check before converting.
#      Test with: "42", "3.14", "hello", "-7"
#      Print "Valid integer: 42" or "Cannot convert: hello" for each.
#      Hint: loop over test_values (see mini-concept above Q6), then use
#      an if/else inside the loop (see mini-concept above Q9).
test_values = ["42", "3.14", "hello", "-7"]
# --- your code here ---


# Q15. Simulate: user enters their height in cm as "168".
#      Convert and print:
#      a) Height in metres (float, 2 dp)
#      b) Height in feet+inches  (1 inch = 2.54 cm; show as e.g. "5 ft 6 in")
height_input = "168"
# --- your code here ---


# Q16. Simulate a tip calculator:
#      bill_input = "47.50", tip_percent_input = "18"
#      Print the tip amount and total bill, each to 2 dp.
bill_input        = "47.50"
tip_percent_input = "18"
# --- your code here ---


# Q17. chr() patterns: print the uppercase alphabet A–Z using a loop and chr().
#      Recall: ord('A') == 65.  Use a for loop with range(26) and chr(65 + i).
#      Hint: see the mini-concept above Q6 for loop syntax.
# --- your code here ---


# Q18. Simulate a multi-input BMI calculator:
#      weight_kg_input = "55", height_m_input = "1.62"
#      Formula: BMI = weight / height**2
#      Print BMI to 1 dp and a category: Underweight (<18.5), Normal (18.5–24.9),
#      Overweight (25–29.9), Obese (>=30).
#      Use an if/elif/else to choose the category — see the mini-concept above Q9.
weight_kg_input = "55"
height_m_input  = "1.62"
# --- your code here ---


# Q19. Conversion chain challenge:
#      Start with integer 9, convert to float, then to string, then back to int,
#      then check if it equals the original 9.  Print each intermediate value
#      and its type, and print True/False for the final equality check.
start = 9
# --- your code here ---


# Q20. Simulate a mini shopping checkout:
#      item_inputs = ["apple:1.20", "bread:2.50", "milk:0.99", "eggs:3.45"]
#      Each string is "name:price".  Split each, convert price to float,
#      and print a receipt with each item and its price (2 dp),
#      then print the total.  (Hint: use .split(":") to separate name and price.)
#      Use a for loop over item_inputs — see the mini-concept above Q6.
item_inputs = ["apple:1.20", "bread:2.50", "milk:0.99", "eggs:3.45"]
# --- your code here ---
