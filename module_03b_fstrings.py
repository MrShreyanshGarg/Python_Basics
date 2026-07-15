# =============================================================
# MODULE 03B — f-Strings (Formatted String Literals)  (~1 hour)
# =============================================================
# f-strings were introduced in Python 3.6 and are the modern,
# preferred way to embed values inside strings.
# Syntax:  f"...{expression}..."

# -------  BASICS  -------

name = "Shreyansh"
age  = 13

# Old ways (still valid, but messier)
print("Hello, " + name + "! You are " + str(age) + " years old.")  # concatenation
print("Hello, %s! You are %d years old." % (name, age))            # %-formatting
print("Hello, {}! You are {} years old.".format(name, age))        # .format()

# Modern f-string — clean and readable
print(f"Hello, {name}! You are {age} years old.")

# Any Python expression works inside {}
print(f"Next year you will be {age + 1}.")
print(f"Name has {len(name)} characters.")
print(f"Name in uppercase: {name.upper()}")
print(f"Is teenager: {13 <= age <= 19}")

# -------  NUMBER FORMATTING  -------

pi    = 3.14159265358979
price = 1234567.89
score = 0.9523

# Decimal places:  {value:.Nf}
print(f"Pi to 2 dp:   {pi:.2f}")       # 3.14
print(f"Pi to 5 dp:   {pi:.5f}")       # 3.14159
print(f"Score %:      {score:.1%}")    # 95.2%

# Thousands separator:  {value:,}
print(f"Price:        {price:,}")      # 1,234,567.89
print(f"Price 2dp:    {price:,.2f}")   # 1,234,567.89

# Scientific notation:  {value:.2e}
print(f"Scientific:   {pi:.2e}")       # 3.14e+00

# Integer formatting
n = 255
print(f"Decimal: {n:d}")   # 255
print(f"Binary:  {n:b}")   # 11111111
print(f"Octal:   {n:o}")   # 377
print(f"Hex:     {n:x}")   # ff
print(f"Hex cap: {n:X}")   # FF

# Sign
pos, neg = 42, -7
print(f"Always show sign: {pos:+}, {neg:+}")   # +42, -7

# -------  ALIGNMENT & PADDING  -------

# {value:<width}  left-align
# {value:>width}  right-align
# {value:^width}  centre
# {value:*^width} centre, padded with * (any fill char)

print(f"{'left':<20}|")          # left-align in 20 chars
print(f"{'right':>20}|")         # right-align
print(f"{'centre':^20}|")        # centred
print(f"{'*centre*':*^20}|")     # centred, * fill

# Padding numbers with zeros
print(f"{7:04d}")     # 0007
print(f"{42:08.2f}")  # 00042.00

# Table formatting
print()
print(f"{'Name':<12} {'Score':>6} {'Grade':^8}")
print("-" * 28)
data = [("Alice", 92, "A"), ("Bob", 75, "B"), ("Shreyansh", 98, "A+")]
for n, s, g in data:
    print(f"{n:<12} {s:>6} {g:^8}")

# -------  EXPRESSIONS & CALLING METHODS  -------

items = [3, 1, 4, 1, 5, 9]

print(f"List:    {items}")
print(f"Sorted:  {sorted(items)}")
print(f"Max:     {max(items)}")
print(f"Sum:     {sum(items)}")

import math
print(f"sqrt(2): {math.sqrt(2):.4f}")

# Conditional expression inside f-string
temperature = 35
print(f"It is {'hot' if temperature > 30 else 'cool'} today.")

# -------  MULTI-LINE f-STRINGS  -------

product = "Laptop"
qty     = 3
unit    = 999.99

receipt = f"""
=== RECEIPT ===
Product : {product}
Qty     : {qty}
Unit    : ${unit:,.2f}
Total   : ${qty * unit:,.2f}
===============
"""
print(receipt)

# -------  f-STRING DEBUGGING (Python 3.8+)  -------
# Add = after the variable name to print name AND value

x = 42
items = [1, 2, 3]
print(f"{x=}")           # x=42
print(f"{items=}")       # items=[1, 2, 3]
print(f"{x * 2 + 1=}")   # x * 2 + 1=85

# -------  NESTING (advanced but useful)  -------

width = 15
value = 3.14159
print(f"{value:{width}.4f}")   # width comes from a variable

# -------  PRACTICE QUESTIONS  -------

# Q1. Given name="Shreyansh" and age=13, print:
#     "Shreyansh is 13 years old and will be 14 next year."
#     Use ONE f-string.
name = "Shreyansh"
age  = 13
# --- your code here ---


# Q2. Given price = 4999.5, print it as:
#     "Price: $4,999.50"
price = 4999.5
# --- your code here ---


# Q3. Print pi (math.pi) to exactly 6 decimal places.
#     Note: 'import math' loads the math module — you will learn about
#     modules in detail in Module 15.  For now, just use math.pi as a
#     ready-made value for pi.
import math
# --- your code here ---


# Q4. Print 0.876 as a percentage with 1 decimal place.
#     Expected: "87.6%"
ratio = 0.876
# --- your code here ---


# Q5. Print the number 42 in decimal, binary, octal, and hex —
#     all on ONE line using one f-string.
#     Expected:  "42  |  101010  |  52  |  2a"
n = 42
# --- your code here ---


# Q6. Print a centred heading inside a box of = signs:
#     ==============================
#         Python f-Strings
#     ==============================
#     (total width = 30)
title = "Python f-Strings"
# --- your code here ---


# --- MINI-CONCEPT: for loops (preview) ---
# A for loop repeats a block of code once for each item in a sequence.
# Syntax:
#   for variable in sequence:
#       # indented body runs once per item
# Examples:
#   for city in ["Berlin", "Tokyo"]:
#       print(city)          # prints Berlin, then Tokyo
#
#   for i in range(1, 4):    # range(1,4) gives 1, 2, 3
#       print(i)
#
# You will learn loops fully in Module 07.  Questions Q7, Q9, Q12, Q15,
# Q18, and Q20 below need a loop to process each item in a list.

# Q7. Format this table neatly with aligned columns:
#     City           Population   Area (km²)
#     ----------------------------------------
#     Berlin          3,645,000     891.68
#     Tokyo          13,960,000     2194.00
#     New York        8,336,000     783.84
cities = [
    ("Berlin",   3_645_000,  891.68),
    ("Tokyo",   13_960_000, 2194.00),
    ("New York", 8_336_000,  783.84),
]
# --- your code here ---


# Q8. Use the f-string debug format (=) to print:
#     x=10, y=20, and the result of x**2 + y**2.
x, y = 10, 20
# --- your code here ---


# Q9. Build a receipt for 5 items with name, qty, price.
#     Show each line total (qty × price) and a grand total.
#     Use f-strings with 2dp for all prices.
cart = [
    ("Notebook",  2, 3.99),
    ("Pen",       5, 0.79),
    ("Backpack",  1, 24.99),
    ("Lunch box", 1, 8.49),
    ("Water bottle", 2, 5.99),
]
# --- your code here ---


# Q10. Without using .upper() or any string method,
#      can you force uppercase inside an f-string?
#      What's the cleanest way?
name = "shreyansh"
# --- your code here ---


# Q11. Given a fraction n/d, print it as a percentage with
#      exactly 2 decimal places, right-aligned in a field of 10 chars.
n, d = 7, 12
# --- your code here ---


# Q12. Print the first 10 squares as a neat two-column table:
#      n     n²
#      --------
#      1       1
#      2       4
#      ...
#      Hint: use a for loop with range(1, 11) — see the mini-concept above Q7.
# --- your code here ---


# Q13. Use a variable as the width inside an f-string format spec.
#      width = 20; print the word "Shreyansh" centred in that width
#      using {value:{width}^} syntax — no hard-coded numbers allowed.
width = 20
value = "Shreyansh"
# --- your code here ---


# Q14. Inside one f-string, embed a conditional that prints "PASS" if
#      score >= 50 and "FAIL" otherwise.  Test with score = 47 and score = 73.
score = 47
# --- your code here ---


# Q15. Loop over the list of planets below and print a numbered list,
#      right-aligning the number in a width-2 field and left-aligning
#      the planet name in a width-12 field.  Expected start:
#       1. Mercury
#       2. Venus
#      ...
#      Hint: use enumerate(planets, start=1) inside a for loop —
#      see the mini-concept above Q7.
planets = ["Mercury", "Venus", "Earth", "Mars",
           "Jupiter", "Saturn", "Uranus", "Neptune"]
# --- your code here ---


# --- MINI-CONCEPT: datetime.date (preview) ---
# The datetime module (covered fully in Module 15) lets you work with dates.
# A date object stores a year, month, and day:
#   from datetime import date
#   birthday = date(2012, 7, 12)    # July 12 2012
# Inside an f-string you can format a date with format codes:
#   f"{birthday:%d %B %Y}"   → "12 July 2012"
#   f"{birthday:%d/%m/%Y}"   → "12/07/2012"
# You will learn the full datetime module in Module 15.

# Q16. You have a datetime object for your birthday.  Print it in two
#      different styles using f-string format codes:
#      a) "12 July 2012"      (%d %B %Y)
#      b) "12/07/2012"        (%d/%m/%Y)
from datetime import date
birthday = date(2012, 7, 12)
# --- your code here ---


# Q17. Print a progress bar for 7 out of 20 steps completed.
#      Build it using f-string padding so the filled and empty portions
#      are padded to the right total width without any loop.
#      Expected (roughly):  [#######             ] 35.0%
done  = 7
total = 20
# --- your code here ---


# Q18. Print a mini leaderboard. Given the list below, loop through it
#      and format each row so the rank (right-aligned, width 2), name
#      (left-aligned, width 14), and score (right-aligned, width 6,
#      with 1 dp) all line up neatly.
#      Hint: use a for loop — see the mini-concept above Q7.
leaderboard = [
    (1, "Shreyansh", 98.5),
    (2, "Priya",     95.0),
    (3, "Arjun",     91.3),
    (4, "Diya",      88.7),
]
# --- your code here ---


# Q19. Use ONE multi-line f-string to build and print a personal
#      ID card with the following info:
#      Name, Age, City, Favourite language, and a divider line of 30 dashes.
#      All label fields should be left-aligned in a width-18 field.
card_name  = "Shreyansh"
card_age   = 13
card_city  = "Hyderabad"
card_lang  = "Python"
# --- your code here ---


# Q20. Combining formats: given the data below, print a currency
#      conversion table.  For each currency, show the currency name
#      (left-aligned, width 12), the rate formatted to 4 dp (width 10),
#      and the converted value of usd_amount formatted with commas and
#      2 dp (width 14).  Use a loop.
#      Hint: for name, rate in rates: — see the mini-concept above Q7.
usd_amount = 1000
rates = [
    ("Euro",        0.9215),
    ("GBP",         0.7923),
    ("JPY",       157.3400),
    ("INR",        83.6700),
    ("AUD",         1.5412),
]
# --- your code here ---
