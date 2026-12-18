"""
TOPIC: Strings

Learning objectives:
- Create strings.
- Use indexing and slicing.
- Use string methods.
- Format strings.
"""

# Creating strings

first_name = "Python"
message = 'Learning Python is useful.'

# Joining strings

full_message = first_name + " is great!"
print(full_message)

# String length

print(len(first_name))

# Indexing

print(first_name[0])
print(first_name[1])

# Negative indexing

print(first_name[-1])

# Slicing

print(first_name[0:3])
print(first_name[2:])

# Common string methods

text = "  hello world  "

print(text.upper())
print(text.lower())
print(text.strip())
print(text.title())
print(text.replace("world", "Python"))

# Checking whether text exists

print("hello" in text)

# F-strings

name = "Alex"
age = 20

print(f"My name is {name} and I am {age} years old.")

# Strings are immutable.
# Methods return new strings rather than changing the original.

original = "hello"
updated = original.upper()

print(original)
print(updated)
