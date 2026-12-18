
"""
TOPIC: Useful Python Operations

Learning objectives:
- Reverse strings and lists using [::-1].
- Split strings and join them together.
- Search for and count characters or words.
- Check whether an item exists using in.
- Check string contents using isalpha() and isdigit().
- Retrieve dictionary values using get().
- Loop through sequences using enumerate().
"""


# =====================================
# 1. Reversing with [::-1]
# =====================================

# Slicing syntax: sequence[start:stop:step], the stop index is exclusive
# A step of negative index moves backwards through the sequence.

word = "Python"

print(word[::-1])       # nohtyP

# Also works with lists.

numbers = [1, 2, 3, 4, 5]

print(numbers[::-1])    # [5, 4, 3, 2, 1]

# This creates a reversed copy.
# It does not change the original sequence.


# =====================================
# 2. split() and join()
# =====================================

# split() separates a string into a list.
# By default, it splits at whitespace.

sentence = "Python is fun"

words = sentence.split()

print(words)            # ['Python', 'is', 'fun']

# You can specify the separator.

colours = "red,green,blue"

colour_list = colours.split(",")

print(colour_list)      # ['red', 'green', 'blue']


# join() combines a list of strings into one string.
# The string before .join() specifies the separator.

words = ["Python", "is", "fun"]

sentence = " ".join(words)

print(sentence)         # Python is fun

# Other separators can be used.

print("-".join(words))  # Python-is-fun
print(",".join(words))  # Python,is,fun

# Important: join() expects strings, not integers.


# =====================================
# 3. find() and count()
# =====================================

# find() returns the position of the first occurrence.
# If the text is not found, it returns -1.

sentence = "I am learning Python"

print(sentence.find("Python"))  # 14
print(sentence.find("Java"))    # -1

# find() is case-sensitive.

print(sentence.find("python"))  # -1

# count() returns how many times something occurs.

word = "banana"

print(word.count("a"))   # 3
print(word.count("n"))   # 2
print(word.count("an"))  # 2

# count() counts non-overlapping occurrences.


# =====================================
# 4. The 'in' operator
# =====================================

# Checks whether something exists in a sequence.

word = "Python"

print("Py" in word)       # True
print("Java" in word)     # False
print("Java" not in word) # True

# Also works with lists.

numbers = [10, 20, 30]

print(20 in numbers)      # True
print(40 in numbers)      # False

# With dictionaries, 'in' checks KEYS.

student = {
    "name": "Alex",
    "age": 20
}

print("name" in student)  # True
print("Alex" in student)  # False


# =====================================
# 5. isalpha() and isdigit()
# =====================================

# isalpha() checks whether all characters are letters.
# Returns True only if the string is non-empty and contains letters only.

print("Python".isalpha())    # True
print("Python3".isalpha())   # False
print("Hello World".isalpha()) # False (contains a space)

# isdigit() checks whether all characters are digits.
# Returns True only if the string is non-empty and contains digit characters only.

print("12345".isdigit())     # True
print("123abc".isdigit())    # False
print("12.5".isdigit())      # False (contains a decimal point)

# These methods return Boolean values: True or False.


# =====================================
# 6. dict.get()
# =====================================

# get() retrieves a value from a dictionary using its key.

student = {
    "name": "Alex",
    "age": 20,
    "course": "Computer Science"
}

print(student.get("name"))    # Alex
print(student.get("age"))     # 20

# What happens if the key does not exist?

print(student.get("grade"))   # None

# You can specify a default value.

print(student.get("grade", "Not available"))
# Not available

# Compare get() with accessing a key directly:
# student["grade"] would raise a KeyError.
# student.get("grade") returns None instead.

# get() does not add a missing key to the dictionary.


# =====================================
# 7. enumerate()
# =====================================

# enumerate() allows you to loop through a sequence
# while keeping track of its index and value.

subjects = ["Python", "Java", "Mathematics"]

for index, subject in enumerate(subjects):
    print(index, subject)

# Output:
# 0 Python
# 1 Java
# 2 Mathematics

# By default, indexing starts at 0.
# You can change the starting number using start=.

for index, subject in enumerate(subjects, start=1):
    print(index, subject)

# Output:
# 1 Python
# 2 Java
# 3 Mathematics

# Useful when you need both the position and the value
# of an item during a loop.


# =====================================
# 8. Exercises
# =====================================

# Exercise 1:
# Reverse the string "Computer Science" using [::-1].

# Exercise 2:
# Split "Python,Java,C" into a list of three languages.

# Exercise 3:
# Join ["I", "love", "Python"] into one sentence.

# Exercise 4:
# Find the position of "world" in "hello world".
# Also count how many times "a" appears in "banana".

# Exercise 5:
# Check whether "Python" exists in the list:
# languages = ["Python", "Java", "C"]

# Exercise 6:
# Check whether "Hello" contains only letters.
# Check whether "12345" contains only digits.

# Exercise 7:
# Given a dictionary containing a person's name and age,
# retrieve their name using get().
# Try retrieving a missing key with a default value.

# Exercise 8:
# Use enumerate() to print the index and value of:
# colours = ["red", "green", "blue"]


# =====================================
# 9. My solutions
# =====================================

# Write your solutions here after attempting
# the exercises independently.

