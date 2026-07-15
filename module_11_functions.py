# =============================================================
# MODULE 11 — Functions  (~2.5 hours)
# =============================================================
# Topics: def, parameters, return, *args, **kwargs, default params,
#         docstrings, multiple return values, recursion

# -------  CONCEPTS  -------

# Basic function
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))

# Default parameters
def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

print(greet_with_title("Smith"))
print(greet_with_title("Smith", "Dr."))

# Multiple return values (returns a tuple)
def min_max(numbers):
    return min(numbers), max(numbers)

lo, hi = min_max([3, 1, 4, 1, 5, 9])
print(lo, hi)

# *args — variable positional arguments
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3))
print(add_all(10, 20, 30, 40))

# **kwargs — variable keyword arguments
def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

display_info(name="Alice", age=30, city="Berlin")

# Combining all parameter types
def func(a, b, *args, keyword_only=False, **kwargs):
    print(a, b, args, keyword_only, kwargs)

func(1, 2, 3, 4, keyword_only=True, x=10)

# Docstrings
def celsius_to_fahrenheit(c):
    """Convert Celsius temperature to Fahrenheit.

    Args:
        c (float): Temperature in Celsius.
    Returns:
        float: Temperature in Fahrenheit.
    """
    return (c * 9 / 5) + 32

help(celsius_to_fahrenheit)     # prints the docstring

# Recursion — a function that calls itself
def factorial(n):
    if n <= 1:              # base case
        return 1
    return n * factorial(n - 1)   # recursive case

print(factorial(5))     # 120

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print([fibonacci(i) for i in range(10)])

# Functions are first-class objects
def square(x):
    return x ** 2

operations = [square, abs, str]
for fn in operations:
    print(fn(-4))

# Passing a function as argument
def apply(func, value):
    return func(value)

print(apply(square, 5))     # 25

# -------  PRACTICE QUESTIONS  -------

# Q1. Write a function is_even(n) that returns True if n is even.
#     Test it on 4, 7, 0, -2.
# --- your code here ---


# Q2. Write a function max_of_three(a, b, c) that returns the largest of 3 numbers.
#     Don't use the built-in max().
# --- your code here ---


# Q3. Write a function celsius_to_all(c) that returns a tuple of
#     (fahrenheit, kelvin) for a given Celsius temperature.
#     Formulas: F = C*9/5+32,  K = C+273.15
# --- your code here ---


# Q4. Write a function count_vowels(text) that returns the count of vowels.
#     It should work for both upper and lower case.
# --- your code here ---


# Q5. Write a function is_palindrome(text) that checks if a string is a
#     palindrome (ignore case and spaces).
# --- your code here ---


# Q6. Write a function calculator(a, b, op="+") where op can be
#     "+", "-", "*", "/". Return the result. Handle division by zero
#     by returning None.
# --- your code here ---


# Q7. Write a function flatten(nested_list) that takes a 2D list and
#     returns a 1D list.
#     flatten([[1,2],[3,4],[5,6]]) → [1, 2, 3, 4, 5, 6]
# --- your code here ---


# Q8. Write a function using **kwargs that creates a formatted address string.
#     The fields are: street, city, country (all optional, default to "").
#     address(street="123 Main St", city="Berlin", country="Germany")
#     → "123 Main St, Berlin, Germany"
# --- your code here ---


# Q9. Write a recursive function power(base, exp) that computes base**exp.
#     Don't use ** or math.pow. Test: power(2, 10).
# --- your code here ---


# Q10. Write a function that accepts any number of strings (*args)
#      and returns them joined by a separator (default: ", ").
#      join_strings("a", "b", "c") → "a, b, c"
#      join_strings("x", "y", sep=" | ") → "x | y"
# --- your code here ---


# Q11. Write a function stats(*numbers) that returns a dict with
#      keys: "min", "max", "sum", "average", "count".
# --- your code here ---


# Q12. Write a recursive countdown(n) that prints n, n-1, ..., 1, "Go!".
# --- your code here ---


# Q13. Refactor this repeated code into a function:
#      area1 = 3.14159 * 5 ** 2
#      area2 = 3.14159 * 7 ** 2
#      area3 = 3.14159 * 12 ** 2
#      Then call your function to get all three areas.
# --- your code here ---


# Q14. Write a function word_frequency(sentence) that returns a dict
#      mapping each word to its count in the sentence.
# --- your code here ---


# Q15. Write a higher-order function apply_twice(func, x) that applies
#      func to x, then applies func to the result.
#      apply_twice(square, 3) → 81   (3**2=9, then 9**2=81)
# --- your code here ---


# Q16. FUNCTION AS RETURN VALUE — write a function make_multiplier(n)
#      that RETURNS a new function.  The returned function should multiply
#      its argument by n.
#      double = make_multiplier(2)
#      triple = make_multiplier(3)
#      print(double(5))   → 10
#      print(triple(5))   → 15
# --- your code here ---


# Q17. MEMOIZATION CONCEPT — the plain fibonacci function is very slow for
#      large n because it recalculates the same values over and over.
#      Re-write it using a dictionary as a cache: before computing fib(n),
#      check if the answer is already in the cache; if yes return it,
#      if no compute it, store it, then return it.
#      Time fibonacci(35) with and without the cache using time.time().
import time
# --- your code here ---


# Q18. DEFAULT MUTABLE ARGUMENT GOTCHA — run this code and explain what
#      goes wrong, then fix it.
#
#      def add_item(item, cart=[]):
#          cart.append(item)
#          return cart
#
#      print(add_item("apple"))   # expected: ['apple']
#      print(add_item("banana"))  # expected: ['banana']  ← why does this fail?
#
#      Hint: the fix is to use None as the default and create a new list inside.
# --- your buggy demo, explanation comment, and fixed version ---


# Q19. DOCSTRING INSPECTION — write a function bmi(weight_kg, height_m)
#      that calculates Body Mass Index (BMI = weight / height**2).
#      Give it a proper multi-line docstring describing what it does,
#      its arguments, return value, and an example.
#      After defining it, print its docstring using print(bmi.__doc__).
# --- your code here ---


# Q20. FUNCTION CHAINING CHALLENGE — write three small functions:
#      remove_spaces(text)  → removes all spaces
#      to_uppercase(text)   → converts to uppercase
#      add_exclamation(text)→ adds "!" at the end
#      Then write a function process(text, *funcs) that applies each
#      function in funcs to text one after the other (like a pipeline).
#      process("hello world", remove_spaces, to_uppercase, add_exclamation)
#      → "HELLOWORLD!"
# --- your code here ---
