# =============================================================
# MODULE 03 — Strings & String Methods  (~1.5 hours)
# =============================================================
# Topics: indexing, slicing, common methods, formatting

# -------  CONCEPTS  -------

s = "Hello, Python!"

# Length
print(len(s))           # 14

# Indexing — 0-based; negative = from the end
print(s[0])             # H
print(s[-1])            # !
print(s[7])             # P

# Slicing  [start : stop : step]   (stop is exclusive)
print(s[0:5])           # Hello
print(s[7:])            # Python!
print(s[:5])            # Hello
print(s[::2])           # Hlo yhn
print(s[::-1])          # !nohtyP ,olleH  (reverse)

# Strings are IMMUTABLE — you can't do s[0] = "h"

# Common methods
text = "  Hello World  "
print(text.strip())         # removes leading/trailing whitespace
print(text.lstrip())        # left strip only
print(text.rstrip())        # right strip only

sentence = "the quick brown fox"
print(sentence.upper())
print(sentence.lower())
print(sentence.title())     # Title Case
print(sentence.capitalize()) # First char upper only

print(sentence.replace("fox", "dog"))
print(sentence.split())         # split by whitespace → list
print(sentence.split("o"))      # split by "o"

words = ["join", "these", "words"]
print(" ".join(words))          # "join these words"
print("-".join(words))          # "join-these-words"

# Finding / checking
print("quick" in sentence)          # True
print(sentence.find("brown"))       # index of first occurrence (or -1)
print(sentence.count("o"))          # count occurrences
print(sentence.startswith("the"))   # True
print(sentence.endswith("fox"))     # True

# Checking string content
print("hello123".isalpha())     # False — has digits
print("hello".isalpha())        # True
print("123".isdigit())          # True
print("Hello World".isspace())  # False

# String formatting
name, score = "Alice", 95.678
print(f"Name: {name}, Score: {score:.2f}")   # 2 decimal places
print(f"{'Centered':^20}")                   # center in 20 chars
print(f"{'Left':<20}|")                      # left-align
print(f"{'Right':>20}|")                     # right-align
print(f"{1000000:,}")                        # 1,000,000

# -------  PRACTICE QUESTIONS  -------

# Q1. Given s = "Programming is fun", print:
#     a) The first 11 characters
#     b) The last 3 characters
#     c) Every second character
#     d) The string reversed
s = "Programming is fun"
# --- your code here ---


# Q2. Given email = "  user@example.com  ", write ONE expression to:
#     strip whitespace AND convert to uppercase.
email = "  user@example.com  "
# --- your code here ---


# Q3. Count how many times the letter 'l' appears in "hello world lollipop".
# --- your code here ---


# Q4. Given full_name = "john michael doe", format it as "John Michael Doe".
full_name = "john michael doe"
# --- your code here ---


# Q5. Check if a string "racecar" is a palindrome (reads same forwards and backwards).
#     Print True or False.
word = "racecar"
# --- your code here ---


# Q6. Given csv = "Alice,30,Engineer,Berlin", split it into individual parts
#     and print each part on its own line.
csv = "Alice,30,Engineer,Berlin"
# --- your code here ---


# Q7. Produce this output using f-string formatting:
#     |    Python    |
#     (the word "Python" centered within a field of 14 chars, surrounded by |)
# --- your code here ---


# Q8. Replace all vowels in "Hello World" with "*".
#     Expected: H*ll* W*rld
#     Hint: chain multiple .replace() calls.
# --- your code here ---


# Q9. Given path = "/home/user/documents/report.pdf"
#     Extract just the filename "report.pdf" using string methods.
path = "/home/user/documents/report.pdf"
# --- your code here ---


# Q10. Write code to check if a password string:
#      - is at least 8 characters long
#      - contains at least one digit
#      Print True if BOTH are satisfied, False otherwise.
password = "MyPass1!"
# --- your code here ---


# Q11. Given sentence = "to be or not to be that is the question"
#      Count the number of words in the sentence.
sentence = "to be or not to be that is the question"
# --- your code here ---


# Q12. Convert 3.14159265 to a string showing exactly 4 decimal places.
#      Expected: "3.1416"   (it rounds)
#      Note: we store pi as a plain variable here — you will learn to import
#      the math module (which has math.pi built in) in Module 04.
pi = 3.14159265
# --- your code here ---


# Q13. Given a = "Hello" and b = "World"
#      Produce "Hello World" without using a space character directly.
#      (use join or another method)
a = "Hello"
b = "World"
# --- your code here ---


# Q14. What does "Python"[1:-1] return? Why?
# --- your answer as a comment, then verify with code ---


# Q15. Given word = "banana", use a slice with a step to extract every other
#      letter starting from index 0.
#      Expected: bnn
word = "banana"
# --- your code here ---


# Q16. A username is stored as "  ShReYaNsH  ".
#      Write ONE expression (chain methods) to strip whitespace and convert
#      it to all lowercase, so you get: "shreyansh"
username = "  ShReYaNsH  "
# --- your code here ---


# Q17. Given sentence = "I love Python and Python loves me"
#      a) How many times does "Python" appear?
#      b) Replace the second "Python" with "Shreyansh".
#         Expected: "I love Python and Shreyansh loves me"
#         Hint: look up str.replace(old, new, count)
sentence = "I love Python and Python loves me"
# --- your code here ---


# Q18. Given phone = "123-456-7890"
#      Check if it starts with "123" and ends with "7890".
#      Also check if ALL characters (ignoring dashes) are digits.
#      Print the results of each check.
phone = "123-456-7890"
# --- your code here ---


# Q19. Use an f-string to print a formatted receipt line like:
#      Item            Price
#      --------------  -----
#      Chocolate Bar   $2.50
#      "Chocolate Bar" should be left-aligned in a 14-char field,
#      "$2.50" should be right-aligned in a 6-char field.
# --- your code here ---


# Q20. Given a long string:
#      text = "Python is easy to learn and easy to use"
#      a) Find the index of the FIRST "easy".
#      b) Find the index of the SECOND "easy".
#         Hint: use find(substring, start) to search from a position.
#      c) Print the slice from the second "easy" to the end of the string.
text = "Python is easy to learn and easy to use"
# --- your code here ---
