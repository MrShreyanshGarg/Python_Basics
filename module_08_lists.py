# =============================================================
# MODULE 08 — Lists  (~2 hours)
# =============================================================
# Topics: create, index, slice, modify, methods, iteration, 2D lists

# -------  CONCEPTS  -------

# Creating lists
nums = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, None]
empty = []
nested = [[1, 2], [3, 4], [5, 6]]

# Indexing and slicing (same as strings)
print(nums[0])      # 1
print(nums[-1])     # 5
print(nums[1:4])    # [2, 3, 4]
print(nums[::-1])   # [5, 4, 3, 2, 1]

# Mutability — lists CAN be changed (unlike strings)
nums[0] = 99
print(nums)         # [99, 2, 3, 4, 5]

# Common list methods
fruits = ["banana", "apple", "cherry"]
fruits.append("date")           # add to end
print(fruits)

fruits.insert(1, "avocado")     # insert at index 1
print(fruits)

fruits.remove("apple")          # remove first occurrence
print(fruits)

popped = fruits.pop()           # remove and return last item
print(popped, fruits)

fruits.pop(0)                   # remove at index 0
print(fruits)

fruits.sort()                   # sort in place (ascending)
print(fruits)

fruits.sort(reverse=True)       # sort descending
print(fruits)

sorted_copy = sorted(fruits)    # returns new sorted list, original unchanged
print(sorted_copy)

fruits.reverse()                # reverse in place
print(fruits)

print(len(fruits))              # length
print("cherry" in fruits)       # membership test
print(fruits.count("cherry"))   # count occurrences
print(fruits.index("cherry"))   # index of first occurrence

fruits.extend(["fig", "grape"]) # add multiple items
print(fruits)

fruits.clear()                  # remove all items
print(fruits)

# Copying lists
a = [1, 2, 3]
b = a           # b is a reference to the SAME list!
b.append(4)
print(a)        # [1, 2, 3, 4] — a changed too!

c = a.copy()    # independent copy
c.append(5)
print(a)        # unchanged
print(c)

# Also: a[:]  or  list(a)

# 2D lists (matrix)
matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
print(matrix[1][2])     # 6  (row 1, col 2)

# Iterate 2D
for row in matrix:
    for val in row:
        print(val, end=" ")
    print()

# List functions
numbers = [4, 2, 7, 1, 9, 3]
print(min(numbers), max(numbers), sum(numbers))

# -------  PRACTICE QUESTIONS  -------

# Q1. Create a list of 5 favourite movies. Print:
#     a) The first movie
#     b) The last movie
#     c) The middle movie
movies = ["Inception", "The Matrix", "Interstellar", "Parasite", "Dune"]
# --- your code here ---


# Q2. Given numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5],
#     a) Count how many times 5 appears.
#     b) Find the index of the first 9.
#     c) Remove the first occurrence of 1.
#     d) Print the sorted list (don't modify original).
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
# --- your code here ---


# Q3. Write code to remove ALL duplicates from a list.
#     original = [1, 2, 2, 3, 4, 4, 4, 5]
#     Expected: [1, 2, 3, 4, 5]  (preserve order)
original = [1, 2, 2, 3, 4, 4, 4, 5]
# --- your code here ---


# Q4. Given a list of numbers, split them into two lists:
#     evens and odds.
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# --- your code here ---


# Q5. Flatten a 2D list into a 1D list using nested loops.
#     matrix = [[1,2,3],[4,5,6],[7,8,9]]
#     Expected: [1, 2, 3, 4, 5, 6, 7, 8, 9]
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# --- your code here ---


# Q6. Rotate a list left by one position.
#     [1, 2, 3, 4, 5] → [2, 3, 4, 5, 1]
lst = [1, 2, 3, 4, 5]
# --- your code here ---


# Q7. Given two lists, produce a list with elements interleaved:
#     a=[1,3,5], b=[2,4,6] → [1,2,3,4,5,6]
a = [1, 3, 5]
b = [2, 4, 6]
# --- your code here ---


# Q8. Find the second largest element in a list WITHOUT sorting.
nums = [10, 5, 8, 20, 15, 3]
# --- your code here ---


# Q9. Given a list of strings, print only those longer than 4 characters.
words = ["cat", "elephant", "dog", "python", "ox", "giraffe"]
# --- your code here ---


# Q10. Reverse a list in-place (using list methods), then print the original
#      (confirm it changed). Then produce a reversed copy without changing the original.
original = [10, 20, 30, 40, 50]
# --- your code here ---


# Q11. Given marks = [55, 78, 90, 45, 67, 88, 92, 34],
#      calculate: total, average, highest, lowest, and number of passing marks (>=50).
marks = [55, 78, 90, 45, 67, 88, 92, 34]
# --- your code here ---


# Q12. Create a 3×3 identity matrix as a list of lists, then print it nicely.
#      Expected:
#      1 0 0
#      0 1 0
#      0 0 1
# --- your code here ---


# Q13. Demonstrate the aliasing problem:
#      Show that b = a and then b[0] = 99 also changes a.
#      Then show how to avoid it with a proper copy.
a = [1, 2, 3]
# --- your code here ---


# Q14. Given a list of numbers, use a loop to compute the running total:
#      nums = [1, 2, 3, 4, 5]
#      Expected output: [1, 3, 6, 10, 15]
nums = [1, 2, 3, 4, 5]
# --- your code here ---


# Q15. List slicing tricks:
#      Given the list below, use slicing (no loops) to:
#      a) Get every other element (elements at even indices: 0, 2, 4, …)
#      b) Get the last three elements
#      c) Get a reversed copy of the list
#      d) Get elements from index 2 up to (but not including) index 7
data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# --- your code here ---


# --- MINI-CONCEPT: sorted() with a key function (preview) ---
# sorted() accepts an optional key= argument: a function applied to each
# element before comparing.  The element itself is not changed — only the
# comparison order is.
#   sorted(words, key=len)             # sort by length (shortest first)
#   sorted(words, key=len, reverse=True)  # longest first
# To sort by two criteria at once, return a tuple from key=:
#   sorted(words, key=lambda w: (len(w), w))  # length first, then alpha
# 'lambda' is an anonymous one-line function — you will learn it in Module 12.
# For now, treat key=len and key=lambda w: ... as ready-made recipes.

# Q16. Sorting with a key:
#      Given a list of words, sort them:
#      a) alphabetically (default)
#      b) by length (shortest first)
#      c) by length descending, then alphabetically for ties
#      Print each sorted list on its own line.
words = ["banana", "fig", "apple", "elderberry", "date", "kiwi"]
# --- your code here ---


# Q17. List as a stack (Last In, First Out):
#      A browser has a "Back" button. Simulate it:
#        - Start with history = []
#        - Visit pages: "home", "about", "contact", "blog"  → push each with append()
#        - User presses Back 2 times → pop() twice and print the page being left
#        - Print the current page (top of stack)
history = []
pages_to_visit = ["home", "about", "contact", "blog"]
# --- your code here ---


# Q18. List as a queue (First In, First Out):
#      Simulate a ticket counter queue:
#        - Customers join: "Alice", "Bob", "Charlie", "Diana"  → append each
#        - Serve 2 customers → remove from the FRONT using pop(0) and print "Serving: <name>"
#        - Print the remaining queue
queue = []
arriving = ["Alice", "Bob", "Charlie", "Diana"]
# --- your code here ---


# Q19. Nested list operations — class gradebook:
#      gradebook holds [student_name, score] pairs.
#      a) Print each student's name and grade (A/B/C/F: >=90/>=75/>=60/else)
#      b) Find and print the name of the highest scorer
#      c) Print the class average
gradebook = [
    ["Shreyansh", 92],
    ["Aarav", 78],
    ["Priya", 65],
    ["Rohan", 88],
    ["Meera", 55],
]
# --- your code here ---


# Q20. Nested list — transpose a matrix:
#      Swap rows and columns of a 3×3 matrix without using zip.
#      Original:          Transposed:
#      1  2  3            1  4  7
#      4  5  6    →       2  5  8
#      7  8  9            3  6  9
#      Hint: create a new 3×3 matrix and fill it using nested loops
#            with transposed[col][row] = original[row][col].
original = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
# --- your code here ---
