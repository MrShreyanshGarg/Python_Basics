# =============================================================
# MODULE 01 — Hello World & Setup  (~1 hour)
# =============================================================
# Topics: print(), comments, running Python scripts, basic syntax

# -------  CONCEPTS  -------

# print() outputs text to the screen
print("Hello, World!")

# You can print multiple items separated by commas
print("Hello", "Python", "Learner!")

# sep= changes what goes between items (default is a space)
print("one", "two", "three", sep="-")

# end= changes what goes at the end (default is newline \n)
print("No newline here", end="")
print(" ... continuing on the same line")

# Printing numbers
print(42)
print(3.14)

# Printing the result of an expression
print(2 + 3)
print("Python" + " " + "is fun")   # string concatenation

# Multi-line strings with triple quotes
print("""
This is
a multi-line
string.
""")

print("this" \
"is " \
"not" \
"a" \
"multiline" \
"string")

print("""
well
      this
      is
      multiline
      """)
# Comments — Python ignores everything after #
# This is a comment — it won't run
print("Comments don't print")  # inline comment

# -------  PRACTICE QUESTIONS  -------
# Try solving each question below.
# Write your code directly after each question.

# Q1. Print your name on one line and your age on the next line.
# --- your code here ---



# Q2. Print the following output using ONE print() statement:
#     Hello
#     World
# Hint: use \n inside a string
# --- your code here ---


# Q3. Print: Python*is*awesome
#     using sep=
# --- your code here ---


# Q4. Print three favourite foods on the same line, separated by " | "
#     e.g.  Pizza | Sushi | Tacos
# --- your code here ---


# Q5. Print the result of: 100 - 37 + 5 * 2
# --- your code here ---


# Q6. Print the following exactly (including the quotes in the output):
#     She said "Hello!"
# Hint: use \" or use single quotes around the string
# --- your code here ---


# Q7. Write a Python script that prints a small welcome banner like:
#     ****************************
#     *  Welcome to Python 101! *
#     ****************************
# --- your code here ---


# Q8. What happens if you run: print("Hello)  (missing closing quote)?
#     Try it in a separate file / REPL and describe the error you see.
# --- your answer as a comment ---


# Q9. Use print() to print the multiplication table row for 5:
#     5 x 1 = 5
#     5 x 2 = 10
#     ...
#     5 x 5 = 25
#     (hard-code the values for now — no loops needed yet)
# --- your code here ---



# Q10. Print "Python" 3 times on a single line with a space between each.
#      Hint: "word" * 3 repeats a string, but you'll need sep as well.
# --- your code here ---



# Q11. Use an escape character to print this exactly (with a tab between columns):
#      Name:    Shreyansh
#      Age:     13
#      Hint: \t is a tab character
# --- your code here ---



# Q12. Print a row of 40 dashes using string repetition (no copy-pasting 40 dashes!).
#      Expected: ----------------------------------------
# --- your code here ---



# Q13. Print the following using a single triple-quoted string:
#      Roses are red,
#      Violets are blue,
#      Python is awesome,
#      And so are you!
# --- your code here ---



# Q14. Print the path below EXACTLY — notice the backslashes:
#      C:\Users\Shreyansh\Documents
#      Hint: use \\ or a raw string r"..."
# --- your code here ---



# Q15. Use print() with sep and end to print a simple box top like:
#      +--+--+--+
#      by printing "+", "--", "+", "--", "+", "--", "+" with sep="" and end="\n"
# --- your code here ---



# Q16. Print the following "staircase" pattern using string repetition.
#      No loops needed — write one print() per row:
#      *
#      **
#      ***
#      ****
#      *****
# --- your code here ---





# Q17. Print your favourite quote with the author on the next line, indented.
#      Example:
#      "The only way to do great work is to love what you do."
#          - Steve Jobs
#      Make sure the quote marks appear in the output.
# --- your code here ---



# Q18. What does print() with NO arguments print?
#      Guess first, then try it. Explain why in a comment.
# --- your answer as a comment, then verify ---



# Q19. Combine sep= and end= in one print() call to produce:
#      10...20...30...| (the | is printed by a second print with no newline trick)
#      Hint: print(10, 20, 30, sep="...", end="...|") then print()
# --- your code here ---

