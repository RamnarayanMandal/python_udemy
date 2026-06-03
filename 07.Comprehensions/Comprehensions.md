I've organized your notes into a clean, interview-ready format.

# Python Comprehensions Notes

## What are Comprehensions?

Comprehensions are a concise and elegant way to create collections in Python using a single line of code.

They allow you to create:

* Lists
* Sets
* Dictionaries
* Generators

Comprehensions are often more readable, concise, and efficient than traditional loops.

---

# Why Do We Use Comprehensions?

Comprehensions help us:

1. Filter items
2. Transform items
3. Create new collections from existing collections
4. Flatten nested structures
5. Perform operations on collections

---

# Advantages of Comprehensions

### 1. Cleaner Code

Traditional Loop:

```python
numbers = []

for i in range(5):
    numbers.append(i)
```

List Comprehension:

```python
numbers = [i for i in range(5)]
```

---

### 2. Better Readability

The code becomes shorter and easier to understand.

---

### 3. Faster Execution

Comprehensions are generally faster than equivalent loops because they are optimized internally by Python.

---

# Types of Comprehensions

Python provides four types of comprehensions:

1. List Comprehension
2. Set Comprehension
3. Dictionary Comprehension
4. Generator Expression

---

# 1. List Comprehension

List comprehensions create a new list by applying an expression to each item in an iterable.

## Syntax

```python
new_list = [expression for item in iterable]
```

With Condition:

```python
new_list = [expression for item in iterable if condition]
```

---

## Example 1: Squares

```python
squares = [x ** 2 for x in range(10)]

print(squares)
```

Output:

```python
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

---

## Example 2: Even Numbers

```python
evens = [x for x in range(20) if x % 2 == 0]

print(evens)
```

Output:

```python
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
```

---

## Example 3: Convert Names to Uppercase

```python
names = ["ram", "shyam", "mohan"]

upper_names = [name.upper() for name in names]

print(upper_names)
```

Output:

```python
['RAM', 'SHYAM', 'MOHAN']
```

---

# 2. Set Comprehension

Set comprehensions create a set.

Sets automatically remove duplicate values.

## Syntax

```python
new_set = {expression for item in iterable}
```

With Condition:

```python
new_set = {expression for item in iterable if condition}
```

---

## Example 1: Unique Squares

```python
unique_squares = {x ** 2 for x in range(10)}

print(unique_squares)
```

Output:

```python
{0, 1, 4, 9, 16, 25, 36, 49, 64, 81}
```

---

## Example 2: Remove Duplicates

```python
numbers = [1, 2, 2, 3, 3, 4, 5]

unique_numbers = {x for x in numbers}

print(unique_numbers)
```

Output:

```python
{1, 2, 3, 4, 5}
```

---

# 3. Dictionary Comprehension

Dictionary comprehensions create dictionaries dynamically.

## Syntax

```python
new_dict = {
    key_expression: value_expression
    for item in iterable
}
```

With Condition:

```python
new_dict = {
    key_expression: value_expression
    for item in iterable
    if condition
}
```

---

## Example 1: Number and Square

```python
squared_dict = {
    x: x ** 2
    for x in range(10)
}

print(squared_dict)
```

Output:

```python
{
0:0,
1:1,
2:4,
3:9,
4:16,
5:25,
6:36,
7:49,
8:64,
9:81
}
```

---

## Example 2: Even Numbers Only

```python
even_square = {
    x: x ** 2
    for x in range(10)
    if x % 2 == 0
}

print(even_square)
```

Output:

```python
{
0:0,
2:4,
4:16,
6:36,
8:64
}
```

---

# 4. Generator Expression

Generator expressions create generators instead of storing all values in memory.

Generators generate values one at a time when needed.

This makes them memory-efficient.

## Syntax

```python
generator = (
    expression
    for item in iterable
)
```

With Condition:

```python
generator = (
    expression
    for item in iterable
    if condition
)
```

---

## Example

```python
squares_generator = (
    x ** 2
    for x in range(10)
)

print(squares_generator)
```

Output:

```python
<generator object>
```

Convert to list:

```python
print(list(squares_generator))
```

Output:

```python
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

---

# List vs Generator

## List Comprehension

```python
nums = [x for x in range(1000000)]
```

* Stores all values in memory.
* Faster access.
* Uses more memory.

---

## Generator Expression

```python
nums = (x for x in range(1000000))
```

* Generates values on demand.
* Uses less memory.
* Best for large datasets.

---

# Nested Comprehension

Used to flatten nested structures.

## Example

```python
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

flat = [
    item
    for row in matrix
    for item in row
]

print(flat)
```

Output:

```python
[1, 2, 3, 4, 5, 6]
```

---

# Real-World Examples

## Filter Active Users

```python
users = [
    {"name": "Ram", "active": True},
    {"name": "Shyam", "active": False},
    {"name": "Mohan", "active": True}
]

active_users = [
    user["name"]
    for user in users
    if user["active"]
]

print(active_users)
```

Output:

```python
['Ram', 'Mohan']
```

---

## File Extensions

```python
files = [
    "a.py",
    "b.js",
    "c.py",
    "d.txt"
]

python_files = [
    file
    for file in files
    if file.endswith(".py")
]

print(python_files)
```

Output:

```python
['a.py', 'c.py']
```

---

# Interview Questions

### What are comprehensions?

Comprehensions are a concise way to create lists, sets, dictionaries, and generators using a single expression.

---

### What are the types of comprehensions?

1. List Comprehension
2. Set Comprehension
3. Dictionary Comprehension
4. Generator Expression

---

### Why use comprehensions?

* Cleaner code
* Better readability
* Faster execution
* Less boilerplate code

---

### Difference between List Comprehension and Generator Expression?

| List Comprehension             | Generator Expression       |
| ------------------------------ | -------------------------- |
| Uses []                        | Uses ()                    |
| Stores all values in memory    | Generates values on demand |
| Faster access                  | Memory efficient           |
| Good for small/medium datasets | Good for large datasets    |

---

# Quick Revision

```python
# List
[x for x in iterable]

# List with condition
[x for x in iterable if condition]

# Set
{x for x in iterable}

# Dictionary
{x: x**2 for x in iterable}

# Generator
(x for x in iterable)
```

### One-Line Definition

Comprehensions provide a concise, readable, and efficient way to create collections in Python from existing iterables.
