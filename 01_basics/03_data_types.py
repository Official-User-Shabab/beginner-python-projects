"""
TOPIC: Python Data Types

Learning objectives:
- Understand common built-in data types.
- Use type() to identify data types.
"""

# Integer

age = 20

# Float

height = 1.75

# String

name = "Alex"

# Boolean

is_student = True

# None

result = None

# List

subjects = ["Computer Science", "Mathematics", "Python"]

# Tuple

coordinates = (10, 20)

# Set

unique_numbers = {1, 2, 3, 3}

# Dictionary

student = {
    "name": "Alex",
    "age": 20
}

# Checking data types

print(type(age))
print(type(height))
print(type(name))
print(type(is_student))
print(type(result))
print(type(subjects))
print(type(coordinates))
print(type(unique_numbers))
print(type(student))

# N.B.

"""
Lists are Ordered, changeable, allows duplicates

Tuples are Ordered, unchangeable, allows duplicates

Sets are Unordered, no duplicates

Dictionaries are Key-value pairs, keys unique
"""
