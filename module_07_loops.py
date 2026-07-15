# =============================================================
# MODULE 07 — Loops: for & while  (~2 hours)
# =============================================================
# Topics: for, while, range(), break, continue, else on loops, enumerate, zip

# -------  CONCEPTS  -------

# --- for loop ---
for i in range(5):          # 0, 1, 2, 3, 4
    print(i, end=" ")
print()

for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(i, end=" ")
print()

for i in range(0, 10, 2):   # step=2: 0, 2, 4, 6, 8
    print(i, end=" ")
print()

for i in range(10, 0, -1):  # countdown
    print(i, end=" ")
print()

# Iterating over a string
for ch in "Hello":
    print(ch, end="-")
print()

# --- while loop ---
count = 0
while count < 5:
    print(count, end=" ")
    count += 1
print()

# Infinite loop with break
n = 1
while True:
    print(n, end=" ")
    n *= 2
    if n > 100:
        break
print()

# continue — skip current iteration
for i in range(10):
    if i % 2 == 0:
        continue        # skip evens
    print(i, end=" ")
print()

# else on a loop — runs when loop exhausts normally (no break)
for i in range(5):
    if i == 10:         # never True
        break
else:
    print("Loop completed without break")

# enumerate — get index AND value
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# enumerate with start index
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# zip — loop over two sequences together
names = ["Alice", "Bob", "Charlie"]
scores = [90, 85, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# Nested loops
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()

# -------  PRACTICE QUESTIONS  -------

# Q1. Print numbers 1 to 20, but replace:
#     multiples of 3 → "Fizz", multiples of 5 → "Buzz",
#     multiples of both → "FizzBuzz"
# --- your code here ---


# Q2. Calculate the sum of all integers from 1 to 100 using a loop.
#     Expected: 5050
# --- your code here ---


# Q3. Print the multiplication table for a given number n=8 (1 through 10).
n = 8
# --- your code here ---


# Q4. Find all factors of 60 using a loop.
#     Expected: 1 2 3 4 5 6 10 12 15 20 30 60
n = 60
# --- your code here ---


# Q5. Reverse a string using a for loop (no slicing).
word = "Python"
# --- your code here ---


# Q6. Count vowels in "The quick brown fox jumps over the lazy dog".
sentence = "The quick brown fox jumps over the lazy dog"
# --- your code here ---


# Q7. Print a right-angle triangle of stars with height 5:
#     *
#     **
#     ***
#     ****
#     *****
# --- your code here ---


# Q8. Use a while loop to find the first power of 2 that exceeds 1000.
# --- your code here ---


# Q9. Use enumerate to print: "1. apple", "2. banana", "3. cherry" etc.
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
# --- your code here ---


# Q10. Given two lists, use zip to print pairs. If lists differ in length,
#      only pair up to the shorter list (zip does this automatically — observe it).
keys = ["name", "age", "city", "country"]
values = ["Alice", 30, "Berlin"]
# --- your code here ---


# Q11. Number guessing game simulation:
#      secret = 37. Check guesses = [10, 50, 37, 20] in order.
#      Print "Too low", "Too high", or "Correct!" and stop when found.
secret = 37
guesses = [10, 50, 37, 20]
# --- your code here ---


# Q12. Compute n! (factorial) using a while loop for n = 10.
n = 10
# --- your code here ---


# Q13. Print a hollow square of stars with side=5:
#      *****
#      *   *
#      *   *
#      *   *
#      *****
side = 5
# --- your code here ---


# Q14. Sum only the even numbers in range 1–50 using continue.
# --- your code here ---


# Q15. Given a list of numbers, find the second largest value using a loop.
#      Don't sort the list.
nums = [3, 1, 4, 1, 5, 9, 2, 6, 5]
# --- your code here ---


# Q16. Print the pattern:
#      1
#      1 2
#      1 2 3
#      1 2 3 4
#      1 2 3 4 5
# --- your code here ---


# Q17. Collatz conjecture: starting from n=27,
#      if even → divide by 2; if odd → multiply by 3 and add 1.
#      Repeat until you reach 1. Count and print the number of steps.
n = 27
# --- your code here ---


# Q18. Accumulator pattern — running word lengths:
#      Given a list of words, use a loop to build a new list where each
#      element is the TOTAL number of characters seen so far (running total
#      of word lengths).
#      words = ["hi", "there", "Shreyansh"] → [2, 7, 16]
words = ["hi", "there", "Shreyansh"]
# --- your code here ---


# Q19. Find all prime numbers between 1 and 50.
#      A number is prime if it is greater than 1 and has no divisors other
#      than 1 and itself. Use a loop inside a loop (or a flag variable).
#      Print the primes on one line, separated by spaces.
# --- your code here ---


# Q20. Pattern printing — number pyramid:
#      Print the following pattern for height = 5:
#          1
#         2 2
#        3 3 3
#       4 4 4 4
#      5 5 5 5 5
#      Hint: each row is right-aligned. Use str.rjust() or end/spaces.
height = 5
# --- your code here ---
