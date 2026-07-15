# =============================================================
# MODULE 13 — File Handling  (~1.5 hours)
# =============================================================
# Topics: open/close, read/write/append, context manager, CSV basics, os.path

# -------  CONCEPTS  -------

import os

# Writing a file
with open("sample.txt", "w") as f:
    f.write("Hello, File World!\n")
    f.write("Second line here.\n")
    f.writelines(["Line 3\n", "Line 4\n", "Line 5\n"])

# ALWAYS use 'with' — it auto-closes the file even on error

# Reading a file — entire content
with open("sample.txt", "r") as f:
    content = f.read()
print(content)

# Reading line by line
with open("sample.txt", "r") as f:
    for line in f:
        print(line.strip())     # strip() removes trailing \n

# Reading all lines into a list
with open("sample.txt", "r") as f:
    lines = f.readlines()
print(lines)

# Read one line at a time
with open("sample.txt", "r") as f:
    first_line = f.readline()
    second_line = f.readline()
print(repr(first_line))

# Appending to a file (doesn't overwrite)
with open("sample.txt", "a") as f:
    f.write("Appended line!\n")

# File modes:
# "r"  → read (default)
# "w"  → write (overwrites)
# "a"  → append
# "r+" → read and write
# "b"  → binary (add to mode: "rb", "wb")

# Check if file exists
print(os.path.exists("sample.txt"))     # True
print(os.path.exists("missing.txt"))    # False

# Get file info
print(os.path.getsize("sample.txt"))    # size in bytes
print(os.path.basename("sample.txt"))  # "sample.txt"
print(os.path.dirname("/some/path/file.txt"))  # "/some/path"

# Working with CSV manually
# Write CSV
with open("students.csv", "w") as f:
    f.write("name,age,grade\n")
    f.write("Alice,20,A\n")
    f.write("Bob,22,B\n")
    f.write("Charlie,21,A\n")

# Read CSV manually
with open("students.csv", "r") as f:
    header = f.readline().strip().split(",")
    print(header)
    for line in f:
        row = line.strip().split(",")
        print(dict(zip(header, row)))

# Using csv module (better approach)
import csv

with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)

# Cleanup sample files
os.remove("sample.txt")
os.remove("students.csv")

# -------  PRACTICE QUESTIONS  -------

# Q1. Write a program that creates a file "my_notes.txt" with 5 lines of text.
#     Then read it back and print: the number of lines, and the longest line.
# --- your code here ---


# Q2. Count the number of words in a file.
#     Create a file with some sentences, then count total words.
# --- your code here ---


# Q3. Write a function that reads a file and returns:
#     (line_count, word_count, char_count)
# --- your code here ---


# Q4. Append 5 random numbers (one per line) to a file "numbers.txt".
#     Run your code twice. Verify that the second run adds to the file, not replaces.
import random
# --- your code here ---


# Q5. Read "numbers.txt" from Q4, convert each line to an integer,
#     and print: sum, average, min, max.
# --- your code here ---


# Q6. Create a CSV file "inventory.csv" with columns: item, quantity, price.
#     Add 5 rows. Then read it back and print the total inventory value
#     (sum of quantity * price for all items).
# --- your code here ---


# Q7. Write a function copy_file(src, dst) that copies a text file.
#     Don't use shutil — read the source and write to dest.
# --- your code here ---


# Q8. Read a text file and write a new file with all lines in UPPER CASE.
# --- your code here ---


# Q9. Write a function find_in_file(filename, keyword) that prints
#     all lines containing the keyword (case-insensitive).
#     Include the line number.
# --- your code here ---


# Q10. Create a file with 10 numbers (one per line).
#      Read them all, sort them, and write the sorted numbers back to a NEW file.
# --- your code here ---


# Q11. Safe file reader: write a function that reads a file and returns its
#      content, but handles FileNotFoundError gracefully by returning None.
# --- your code here ---


# Q12. Write a mini phone book to file:
#      - save(name, number) → appends "name,number\n" to "phonebook.txt"
#      - lookup(name) → searches file and returns number or "Not found"
# --- your code here ---


# Q13. Read only lines 2 to 4 (1-based) from a file.
#      Create a file with 6 lines, then print only lines 2, 3, and 4.
#      Hint: use readlines() and list slicing.
# --- your code here ---


# Q14. Write a function file_stats(filename) that prints a report like:
#          Lines : 5
#          Words : 23
#          Chars : 134
#          Largest line: "This is the longest line in the file."
#      Create a sample file and call the function on it.
# --- your code here ---


# Q15. Search a file for a keyword and report every match like a search engine.
#      Write search_file(filename, keyword) that prints:
#          Line 3: "...the matching line text..."
#      for every line containing the keyword (case-insensitive).
#      Create a text file with at least 6 lines and test it.
# --- your code here ---


# Q16. Write a function write_table(filename, headers, rows) that writes
#      a neatly formatted text table to a file, then prints it.
#      Example call:
#          write_table("report.txt",
#                      ["Name", "Score", "Grade"],
#                      [["Shreyansh", 95, "A"],
#                       ["Alice",     87, "B"],
#                       ["Bob",       72, "C"]])
#      Each column should be padded to a fixed width so values line up.
# --- your code here ---


# Q17. Word frequency counter: read a text file and build a dict of
#      {word: count} for every word (lowercase, strip punctuation).
#      Print the top 5 most common words.
#      Create a paragraph-length sample file to test on.
import string
# --- your code here ---


# Q18. Merge two files into one.
#      Create "part1.txt" and "part2.txt" each with 3 lines.
#      Write merge_files(file1, file2, output) that writes all lines
#      from file1 followed by all lines from file2 into output.
#      Read and print the merged file to verify.
# --- your code here ---


# Q19. Log file analyser: create "app.log" with lines like:
#          INFO  App started
#          ERROR Could not connect to server
#          INFO  User logged in
#          WARNING Low disk space
#          ERROR Timeout reached
#      Write a function analyse_log(filename) that returns a dict:
#          {"INFO": 2, "ERROR": 2, "WARNING": 1}
#      (counts per log level). Print the result.
# --- your code here ---


# Q20. Directory file lister: use os.listdir() to list all .txt files
#      in the current folder, print each filename with its size in bytes,
#      and then print the name of the largest .txt file.
#      (Run this after the earlier questions have created some .txt files.)
import os
# --- your code here ---
