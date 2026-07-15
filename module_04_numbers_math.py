# =============================================================
# MODULE 04 — Numbers & Math Operations  (~1.5 hours)
# =============================================================
# Topics: int, float, operators, operator precedence, math module

# -------  CONCEPTS  -------

# Basic arithmetic
print(10 + 3)   # 13  — addition
print(10 - 3)   # 7   — subtraction
print(10 * 3)   # 30  — multiplication
print(10 / 3)   # 3.333... — division (always returns float)
print(10 // 3)  # 3   — floor division (integer result)
print(10 % 3)   # 1   — modulo (remainder)
print(10 ** 3)  # 1000 — exponentiation

# Augmented assignment
x = 10
x += 5;  print(x)   # 15
x -= 3;  print(x)   # 12
x *= 2;  print(x)   # 24
x //= 5; print(x)   # 4
x **= 3; print(x)   # 64

# Operator precedence (PEMDAS/BODMAS)
print(2 + 3 * 4)        # 14  (not 20) — * before +
print((2 + 3) * 4)      # 20
print(2 ** 3 ** 2)      # 512 — ** is right-associative: 2**(3**2) = 2**9

# Integer vs float
print(type(7))          # int
print(type(7.0))        # float
print(type(7 / 2))      # float  (even if divisible)
print(type(7 // 2))     # int

# Built-in number functions
print(abs(-42))         # 42
print(round(3.7))       # 4
print(round(3.14159, 2)) # 3.14
print(max(3, 7, 1))     # 7
print(min(3, 7, 1))     # 1
print(sum([1, 2, 3, 4])) # 10
print(pow(2, 8))        # 256 — same as 2**8

# The math module
import math

print(math.pi)          # 3.141592653589793
print(math.e)           # 2.718...
print(math.sqrt(144))   # 12.0
print(math.ceil(4.2))   # 5   — round up
print(math.floor(4.9))  # 4   — round down
print(math.log(100, 10)) # 2.0 — log base 10 of 100
print(math.factorial(5)) # 120
print(math.gcd(12, 8))  # 4

# Infinity and NaN
print(math.inf)
print(float('inf') > 10**9)  # True

# -------  PRACTICE QUESTIONS  -------

# Q1. Calculate the area and circumference of a circle with radius = 7.
#     Use math.pi. Print both to 4 decimal places.
import math
radius = 7
# --- your code here ---


# Q2. What is the remainder when 2 ** 10 is divided by 7?
# --- your code here ---


# Q3. Write an expression that returns True if a number n is even.
n = 48
# --- your code here ---


# Q4. Compute: 5 + 3 * 2 - 10 / 5 + 2 ** 3
#     First predict the result (show your working as a comment), then verify.
# --- your answer ---


# Q5. Given temperature in Celsius, convert to Fahrenheit.
#     Formula: F = (C * 9/5) + 32
#     Test with: 0°C → 32°F, 100°C → 212°F, 37°C → 98.6°F
celsius = 37
# --- your code here ---


# Q6. A store sells items at $9.99 each. You have $75.
#     a) How many can you buy?  (use floor division)
#     b) How much money is left?  (use modulo)
# --- your code here ---


# Q7. Without using math.sqrt, compute the hypotenuse of a right triangle
#     with legs a=3, b=4.  Use ** operator.
a, b = 3, 4
# --- your code here ---


# Q8. Round 2.675 to 2 decimal places. Is the result what you expect?
#     Why or why not? (research "floating point" if unsure)
# --- your code + comment ---


# Q9. What is the result of -7 % 3 in Python? Is it what you'd expect?
#     Python's modulo always returns a non-negative result when the divisor is positive.
# --- your code + comment ---


# Q10. Calculate compound interest:
#      Principal = 1000, rate = 5% per year, time = 10 years
#      Formula: A = P * (1 + r/100) ** t
P, r, t = 1000, 5, 10
# --- your code here ---


# Q11. Write code to determine how many digits the integer 123456789 has.
#      Hint: use math.log10() or str() + len()
n = 123456789
# --- your code here ---


# Q12. Produce the multiplication table for 7 (7×1 through 7×10)
#      using only print and arithmetic — no loops.
#      (Yes, this is tedious on purpose — you'll appreciate loops in Module 07!)
# --- your code here ---


# Q13. Use math.floor, math.ceil, and round to process the value 7.5.
#      Print each result.  Notice that round(7.5) may surprise you —
#      Python uses "banker's rounding". Add a comment explaining what you see.
import math
val = 7.5
# --- your code here ---


# Q14. Find the greatest common divisor (GCD) and least common multiple (LCM)
#      of 48 and 36.  Use math.gcd.  For LCM use the formula: lcm = a*b // gcd(a,b)
a, b = 48, 36
# --- your code here ---


# Q15. Use math.log2 to figure out: "how many bits does it take to store
#      the number 1000?"  (Answer: ceil of log2(1000))
n = 1000
# --- your code here ---


# Q16. Integer tricks — predict then verify:
#      a)  What is  -17 // 5   in Python?  (floor division, not truncation!)
#      b)  What is  -17 %  5?
#      Write both results as a comment first, then print to check.
# --- your comment + code ---


# Q17. Explore Python's bitwise operators on n = 60 (binary: 0011 1100):
#      a) n << 2   (left shift by 2)
#      b) n >> 2   (right shift by 2)
#      c) n & 15   (AND with 0000 1111)
#      d) n | 3    (OR  with 0000 0011)
#      Print each result and its binary form.
n = 60
# --- your code here ---


# Q18. Generate the first 10 numbers in the Fibonacci sequence using only
#      augmented assignment and no loops — just repeated lines.
#      Start: a, b = 0, 1
#      Print each value as you go.
a, b = 0, 1
# --- your code here ---


# Q19. A ball is dropped from 100 m. Each bounce reaches 60% of the
#      previous height.  Without a loop, calculate and print the height
#      after bounce 1, 2, 3, 4, and 5 (use ** and round to 2 dp).
start_height = 100
bounce_factor = 0.6
# --- your code here ---


# Q20. Number patterns — print the following using arithmetic only:
#      a) The sum of all integers from 1 to 100 (formula: n*(n+1)//2)
#      b) The sum of all ODD integers from 1 to 99 (formula: n**2 where n = count of odds)
#      c) Check whether 97 is prime by testing divisibility by 2, 3, 5, 7
#         (a number > 1 is prime if none of those divide it evenly).
#         Print True or False using a single boolean expression.
# --- your code here ---
