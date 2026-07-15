# =============================================================
# MODULE 10 — Dictionaries  (~2 hours)
# =============================================================
# Topics: create, access, modify, methods, iteration, nested dicts

# -------  CONCEPTS  -------

# Dictionaries: key-value pairs, ordered (Python 3.7+), keys must be unique
person = {
    "name": "Alice",
    "age": 30,
    "city": "Berlin"
}

# Accessing values
print(person["name"])           # Alice
print(person.get("age"))        # 30
print(person.get("email"))      # None (no KeyError)
print(person.get("email", "N/A"))  # default value

# Modifying
person["age"] = 31              # update
person["email"] = "alice@example.com"   # add new key
del person["city"]              # delete key
removed = person.pop("email")   # remove and return
print(removed, person)

# Checking keys
print("name" in person)         # True
print("city" in person)         # False

# Dictionary methods
inventory = {"apples": 5, "bananas": 3, "cherries": 12}

print(inventory.keys())         # dict_keys(['apples', 'bananas', 'cherries'])
print(inventory.values())       # dict_values([5, 3, 12])
print(inventory.items())        # dict_items([('apples', 5), ...])

# Iterating
for key in inventory:
    print(key)

for value in inventory.values():
    print(value)

for key, value in inventory.items():
    print(f"{key}: {value}")

# Merging dicts
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}     # unpacking (Python 3.5+)
print(merged)

dict1.update(dict2)             # update in place
print(dict1)

# Nested dictionaries
students = {
    "Alice": {"grade": "A", "score": 92},
    "Bob":   {"grade": "B", "score": 84},
}
print(students["Alice"]["score"])    # 92

# setdefault — add key only if it doesn't exist
inventory.setdefault("oranges", 0)
print(inventory)

# Dict from two lists using zip
keys = ["name", "age", "city"]
values = ["Bob", 25, "Paris"]
d = dict(zip(keys, values))
print(d)

# Counting with dicts
text = "hello world"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)

# -------  PRACTICE QUESTIONS  -------

# Q1. Create a dictionary for a car: make, model, year, colour.
#     Print each attribute on its own line as "key: value".
# --- your code here ---


# Q2. Given a sentence, count the frequency of each word.
sentence = "the cat sat on the mat the cat"
# --- your code here ---


# Q3. Invert a dictionary (swap keys and values).
#     original = {"a": 1, "b": 2, "c": 3}
#     Expected: {1: "a", 2: "b", 3: "c"}
original = {"a": 1, "b": 2, "c": 3}
# --- your code here ---


# Q4. Given a list of words, group them by their first letter.
#     words = ["apple", "banana", "avocado", "blueberry", "cherry", "apricot"]
#     Expected: {"a": ["apple","avocado","apricot"], "b": ["banana","blueberry"], ...}
words = ["apple", "banana", "avocado", "blueberry", "cherry", "apricot"]
# --- your code here ---


# Q5. Student gradebook: given the dict below,
#     a) Find the student with the highest score.
#     b) Print all students with score >= 80.
#     c) Calculate class average.
gradebook = {
    "Alice": 92, "Bob": 75, "Charlie": 88,
    "Diana": 95, "Eve": 67, "Frank": 80
}
# --- your code here ---


# Q6. Safe nested access: given the nested dict below,
#     safely retrieve Alice's email (it doesn't exist).
#     Don't raise a KeyError — use .get() chaining.
data = {
    "Alice": {"age": 30, "city": "Berlin"},
    "Bob":   {"age": 25, "email": "bob@example.com"}
}
# --- your code here ---


# Q7. Count character frequency in a string using a dictionary.
#     Don't count spaces. Print in sorted order of character.
text = "programming"
# --- your code here ---


# Q8. Merge two dictionaries. If a key exists in both, keep the HIGHER value.
d1 = {"a": 5, "b": 3, "c": 8}
d2 = {"b": 7, "c": 2, "d": 4}
# --- your code here ---


# Q9. Given a phone book (dict), write code to:
#     a) Look up a name (use get with a "Not found" default)
#     b) Add a new entry
#     c) Delete an entry
#     d) Print all contacts sorted by name
phone_book = {
    "Alice": "555-1234",
    "Bob": "555-5678",
    "Charlie": "555-9012"
}
# --- your code here ---


# Q10. Given a list of dicts representing products, find:
#      a) The most expensive product
#      b) Average price
#      c) All products under $50
products = [
    {"name": "Book",    "price": 12.99},
    {"name": "Laptop",  "price": 899.99},
    {"name": "Pen",     "price": 2.49},
    {"name": "Monitor", "price": 249.00},
    {"name": "Mouse",   "price": 29.99},
]
# --- your code here ---


# Q11. Build a histogram (character counts) as a dict and display it visually.
#      word = "mississippi"
#      Expected output:
#        m: *
#        i: ****
#        s: ****
#        p: **
word = "mississippi"
# --- your code here ---


# Q12. Create a dict of square numbers: {1: 1, 2: 4, 3: 9, ..., 10: 100}
#      using a loop (not manually).
# --- your code here ---


# Q13. Rewrite Q12 using a DICT COMPREHENSION (one line).
#      Then write another dict comprehension that keeps only the squares
#      where the key is odd.
# --- your code here ---


# Q14. You have a nested dictionary of student scores across subjects.
#      Add a new subject "Art" with score 88 for Alice, and update
#      Bob's "Math" score from 70 to 85.  Print the updated dict.
students = {
    "Alice": {"Math": 95, "Science": 89, "English": 78},
    "Bob":   {"Math": 70, "Science": 82, "English": 91},
}
# --- your code here ---


# Q15. Use collections.Counter to count how many times each word
#      appears in the sentence below.  Then print the 3 most common words.
#      Hint: Counter has a .most_common(n) method.
from collections import Counter
review = "the food was great the service was great and the view was amazing"
# --- your code here ---


# Q16. Use collections.defaultdict to group a list of (student, subject)
#      pairs into a dict where each student maps to a LIST of subjects.
#      Don't use setdefault — use defaultdict(list) instead.
from collections import defaultdict
enrollments = [
    ("Alice", "Math"), ("Bob", "Science"), ("Alice", "English"),
    ("Charlie", "Math"), ("Bob", "Math"), ("Charlie", "Art"),
]
# --- your code here ---


# Q17. SORTING DICTS — given the inventory below:
#      a) Print items sorted alphabetically by name (key)
#      b) Print items sorted by quantity (value), lowest first
#      c) Print items sorted by quantity, highest first
inventory = {"bananas": 12, "apples": 5, "oranges": 8, "grapes": 20, "kiwis": 3}
# --- your code here ---


# Q18. MERGING STRATEGIES — you have an old config and a user config.
#      The user config should OVERRIDE the old one for shared keys.
#      a) Merge using ** unpacking (newer Python style)
#      b) Merge using .update()
#      c) Merge using the | operator (Python 3.9+, wrap in try/except if needed)
#      Print the merged result from each method and confirm they match.
old_config  = {"theme": "light", "font_size": 12, "language": "en", "timeout": 30}
user_config = {"theme": "dark",  "font_size": 14, "notifications": True}
# --- your code here ---


# Q19. DICT COMPREHENSION with transformation — given a list of temperatures
#      in Celsius, build a dict {celsius: fahrenheit} for each value.
#      Formula: F = C * 9/5 + 32
celsius_values = [0, 20, 37, 100, -40]
# --- your code here ---


# Q20. CHALLENGE — word length index.
#      Given the sentence below, build a dict where each KEY is a word length
#      and the VALUE is a LIST of unique words that have that length,
#      sorted alphabetically.  Use a dict comprehension or defaultdict.
#      Ignore punctuation, make everything lowercase.
text = "Python is fun and Python is powerful and easy to learn"
# --- your code here ---
