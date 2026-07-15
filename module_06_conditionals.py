# =============================================================
# MODULE 06 — Conditional Statements  (~2 hours)
# =============================================================
# Topics: if / elif / else, comparison ops, logical ops, nested if, ternary

# -------  CONCEPTS  -------

# if / elif / else
age = 20
if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
elif age < 65:
    print("Adult")
else:
    print("Senior")

# Comparison operators
print(5 == 5)   # True   equal
print(5 != 4)   # True   not equal
print(5 > 3)    # True   greater than
print(5 < 3)    # False  less than
print(5 >= 5)   # True   greater or equal
print(5 <= 4)   # False  less or equal

# Logical operators: and, or, not
x = 10
print(x > 5 and x < 20)    # True — both must be true
print(x < 5 or x > 8)      # True — at least one must be true
print(not (x == 10))        # False

# Chained comparisons (Pythonic!)
print(1 < x < 20)           # True — cleaner than 1 < x and x < 20

# Truthy / falsy in conditions
name = ""
if name:
    print(f"Hello, {name}")
else:
    print("No name provided")    # runs because "" is falsy

# 'in' and 'not in'
vowels = "aeiou"
letter = "e"
print(letter in vowels)      # True
print("z" not in vowels)     # True

# Ternary (one-line if)
score = 75
result = "Pass" if score >= 50 else "Fail"
print(result)

# Nested if
logged_in = True
is_admin = False
if logged_in:
    if is_admin:
        print("Admin dashboard")
    else:
        print("User dashboard")
else:
    print("Please log in")

# is vs ==
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)   # True  — same content
print(a is b)   # False — different objects
print(a is c)   # True  — same object

# -------  PRACTICE QUESTIONS  -------

# Q1. Grade calculator: given a score (0–100), print the letter grade.
#     90–100 → A, 80–89 → B, 70–79 → C, 60–69 → D, below 60 → F
score = 82
# --- your code here ---


# Q2. Fizz-Buzz (classic!):
#     For n = 15, print "FizzBuzz" if divisible by both 3 and 5,
#     "Fizz" if only by 3, "Buzz" if only by 5, else print the number.
n = 15
# --- your code here ---


# Q3. Given two numbers a and b, print the larger one.
#     If equal, print "They are equal."
a, b = 42, 27
# --- your code here ---


# Q4. Leap year check: a year is a leap year if:
#     - divisible by 4, AND
#     - NOT divisible by 100, UNLESS also divisible by 400
year = 2000
# --- your code here ---


# Q5. BMI calculator: given weight (kg) and height (m):
#     BMI = weight / height**2
#     Under 18.5 → Underweight, 18.5–24.9 → Normal,
#     25–29.9 → Overweight, 30+ → Obese
weight, height = 70, 1.75
# --- your code here ---


# Q6. Given a character, determine if it is:
#     a vowel, a consonant, a digit, or "other"
char = "7"
# --- your code here ---


# Q7. Write a login simulator:
#     correct_username = "admin", correct_password = "secret"
#     Given a username and password, print "Access granted" or "Access denied".
correct_username = "admin"
correct_password = "secret"
username = "admin"
password = "wrong"
# --- your code here ---


# Q8. Three sides of a triangle: a=3, b=4, c=5.
#     Check if they form a valid triangle (sum of any two sides > third).
#     If valid, also check if it's equilateral, isosceles, or scalene.
a, b, c = 3, 4, 5
# --- your code here ---


# Q9. Rewrite this nested if as a single if with logical operators:
#     if age >= 18:
#         if has_id:
#             print("Can enter")
age = 21
has_id = True
# --- your code here ---


# Q10. Use a ternary expression to assign:
#      "even" if a number is even, "odd" if it is odd.
num = 17
# --- your code here ---


# Q11. Given a month number (1–12), print the number of days in that month.
#      Assume non-leap year. Use elif chains.
month = 9
# --- your code here ---


# Q12. Rock-Paper-Scissors (no loops):
#      player = "rock", computer = "scissors"
#      Print who wins (or "Draw")
player = "rock"
computer = "scissors"
# --- your code here ---


# Q13. Write a simple number category checker:
#      Given n, print "negative", "zero", or "positive",
#      AND print "even" or "odd" (only when n != 0).
n = -4
# --- your code here ---


# Q14. Given password = "Ab3!", check:
#      - length >= 8 → False here: should print "Too short"
#      - contains a digit → True
#      - contains uppercase → True
#      Print one message summarising what's missing (or "Strong password").
password = "Ab3!"
# --- your code here ---


# Q15. Nested ternary — movie ticket pricing:
#      age < 5   → "Free"
#      age < 13  → "Child ticket: $8"
#      age < 65  → "Adult ticket: $15"
#      else      → "Senior ticket: $10"
#      Use a nested ternary expression (all on one line) to set the variable `ticket`.
age = 10
# --- your code here ---


# Q16. Chained comparisons — valid exam score:
#      An exam score is valid only if it is between 0 and 100 (inclusive).
#      Use a chained comparison (e.g. 0 <= score <= 100) to check.
#      Print "Valid score" or "Invalid score".
score = 105
# --- your code here ---


# Q17. Combining logical operators — roller-coaster ride:
#      A person can ride if:
#        - height >= 120 cm  AND
#        - age >= 10         AND
#        - (not health_issue)
#      Print "You can ride!" or "Sorry, you cannot ride."
height = 135
age = 12
health_issue = False
# --- your code here ---


# Q18. Real-world scenario — online shopping discount:
#      Rules (apply the FIRST matching rule):
#        - cart_total >= 200 and is_member → 25% off
#        - cart_total >= 200               → 15% off
#        - is_member                       → 10% off
#        - otherwise                       → no discount
#      Print the discount percentage and the final price.
cart_total = 250
is_member = False
# --- your code here ---


# Q19. Game logic — RPG battle outcome:
#      A hero wins if:
#        - hero_hp > 0  AND  hero_attack > enemy_defense
#      It's a draw if:
#        - both are alive (hp > 0) but hero_attack <= enemy_defense
#      Otherwise the hero loses.
#      Print "Hero wins!", "Draw!", or "Hero loses!"
hero_hp = 80
hero_attack = 45
enemy_defense = 40
enemy_hp = 50
# --- your code here ---


# Q20. Real-world scenario — smart thermostat:
#      Given the current temperature and the time of day (hour, 0–23):
#        - If hour is between 6 and 22 (daytime):
#            temp < 18 → print "Heating ON"
#            18 <= temp <= 24 → print "Temperature is comfortable"
#            temp > 24 → print "Cooling ON"
#        - If it's night-time (hour < 6 or hour >= 23):
#            Always print "Night mode: target temperature 16°C"
#      Hint: use a nested if inside the daytime branch.
temperature = 27
hour = 14
# --- your code here ---
