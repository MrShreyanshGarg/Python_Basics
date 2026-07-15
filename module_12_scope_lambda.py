# =============================================================
# MODULE 12 — Scope & Lambda  (~1.5 hours)
# =============================================================
# Topics: local/global/enclosing scope, LEGB rule, lambda, map, filter, sorted

# -------  CONCEPTS  -------

# --- SCOPE (LEGB: Local → Enclosing → Global → Built-in) ---

x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)   # local

    inner()
    print(x)       # enclosing

outer()
print(x)           # global

# global keyword — modify a global variable from inside a function
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(counter)  # 2

# nonlocal — modify enclosing scope variable
def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = make_counter()
print(c())   # 1
print(c())   # 2
print(c())   # 3

# Variables created inside a function are LOCAL — invisible outside
def func():
    local_var = 42

func()
# print(local_var)  # NameError!

# --- LAMBDA (anonymous functions) ---

# Syntax: lambda parameters: expression
square = lambda x: x ** 2
print(square(5))    # 25

add = lambda a, b: a + b
print(add(3, 4))    # 7

# Where lambdas shine — as arguments to other functions

# sorted() with key
people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
sorted_by_age = sorted(people, key=lambda p: p[1])
print(sorted_by_age)

words = ["banana", "apple", "cherry", "date"]
sorted_by_len = sorted(words, key=lambda w: len(w))
print(sorted_by_len)

# map() — apply a function to every element
nums = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, nums))
print(squared)

names = ["alice", "bob", "charlie"]
capitalised = list(map(str.capitalize, names))   # pass function by name
print(capitalised)

# filter() — keep elements where function returns True
evens = list(filter(lambda x: x % 2 == 0, range(1, 11)))
print(evens)

positives = list(filter(None, [-2, 0, 3, -1, 5, 0]))  # filter(None, ...) removes falsy
print(positives)

# Combining map + filter
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, range(1, 11))))
print(result)   # squares of even numbers 1–10

# -------  PRACTICE QUESTIONS  -------

# Q1. What does this code print? Explain why.
#     x = 10
#     def f():
#         print(x)   # ?
#     f()
x = 10
def f():
    print(x)
f()
# --- your explanation ---


# Q2. What does this code print?
#     x = 10
#     def f():
#         x = 20
#         print(x)
#     f()
#     print(x)
# --- predict, then run it ---


# Q3. Fix this code so that total is correctly updated:
total = 0
def add_to_total(n):
    total += n          # this will raise UnboundLocalError — fix it
# add_to_total(5)       # (uncomment after fixing)
# --- your code here ---


# Q4. Write a lambda that returns True if a number is positive.
#     Test it on 5, -3, 0.
# --- your code here ---


# Q5. Sort this list of dicts by "price" ascending, then by "name" alphabetically.
products = [
    {"name": "Banana", "price": 0.99},
    {"name": "Apple",  "price": 1.50},
    {"name": "Cherry", "price": 3.00},
    {"name": "Avocado","price": 1.50},
]
# --- your code here ---


# Q6. Use map() to convert a list of temperatures from Celsius to Fahrenheit.
celsius = [0, 20, 37, 100]
# --- your code here ---


# Q7. Use filter() to keep only words longer than 5 characters.
words = ["python", "is", "a", "powerful", "language"]
# --- your code here ---


# Q8. Write a one-liner using map() + filter() that:
#     Takes numbers 1–20, keeps only those divisible by 3, then cubes them.
# --- your code here ---


# Q9. Sort strings by their LAST character:
#     ["abc", "bbd", "aba", "ccc"] → ["abc", "aba", "bbd", "ccc"]
words = ["abc", "bbd", "aba", "ccc"]
# --- your code here ---


# Q10. Create a make_multiplier(n) function that returns a lambda
#      which multiplies its argument by n.
#      double = make_multiplier(2); triple = make_multiplier(3)
#      double(5) → 10, triple(5) → 15
# --- your code here ---


# Q11. What is the LEGB rule? Describe each letter with one line and
#      give a code example showing all four levels.
# --- your explanation + code ---


# Q12. Use sorted() with a lambda to sort this list of strings
#      CASE-INSENSITIVELY (i.e. "banana" and "Banana" treated as same).
words = ["Banana", "apple", "Cherry", "date", "Apricot"]
# --- your code here ---


# Q13. A closure "remembers" the enclosing scope. Write a function
#      make_greeting(greeting) that returns a function which takes a name
#      and prints e.g. "Hello, Shreyansh!" or "Hey, Shreyansh!".
#      Create two versions: one with "Hello" and one with "Hey".
# --- your code here ---


# Q14. Write a function make_power(exp) that returns a lambda which raises
#      its argument to the power exp.
#      square = make_power(2); cube = make_power(3)
#      square(4) → 16, cube(3) → 27
# --- your code here ---


# Q15. Use nonlocal to build a countdown function.
#      make_countdown(start) should return a function that each time it is
#      called returns the next number counting DOWN from start to 0,
#      then keeps returning 0.
#      cd = make_countdown(3)
#      cd() → 3, cd() → 2, cd() → 1, cd() → 0, cd() → 0
# --- your code here ---


# Q16. Store lambdas INSIDE a dictionary as a simple calculator.
#      ops = {"+": lambda a,b: ..., "-": ..., "*": ..., "/": ...}
#      Then use it: ops["+"](10, 3) → 13, ops["*"](4, 5) → 20
# --- your code here ---


# Q17. Use functools.reduce() with a lambda to:
#      (a) find the product of all numbers in a list  [1,2,3,4,5] → 120
#      (b) find the largest number without using max()
from functools import reduce
numbers = [3, 7, 2, 9, 4, 6]
# --- your code here ---


# Q18. Chain map(), filter(), and sorted() with lambdas in ONE expression:
#      Start with words = ["hello", "WORLD", "python", "IS", "fun", "GREAT"]
#      Step 1 — filter: keep only words with 4 or more characters
#      Step 2 — map: convert each to Title Case
#      Step 3 — sorted: sort alphabetically by the last letter of each word
#      Print the final result.
words = ["hello", "WORLD", "python", "IS", "fun", "GREAT"]
# --- your code here ---


# Q19. A closure-based "secret vault":
#      Write make_vault(secret) that returns TWO functions as a tuple:
#      (lock, unlock) where:
#        lock()         → prints "Vault is locked."
#        unlock(key)    → prints the secret if key == "open sesame",
#                         otherwise prints "Wrong key!"
#      The secret must never be accessible from outside — only through unlock().
# --- your code here ---


# Q20. Leaderboard sorter — given this list of player dicts, sort it by
#      SCORE descending; if scores are tied, sort by NAME ascending.
#      Use sorted() with a lambda that returns a tuple as the key.
players = [
    {"name": "Shreyansh", "score": 95},
    {"name": "Alice",     "score": 87},
    {"name": "Bob",       "score": 95},
    {"name": "Charlie",   "score": 72},
    {"name": "Zara",      "score": 87},
]
# --- your code here ---
