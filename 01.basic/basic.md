# Python Basics Notes

## What is Python?

Python is a high-level, interpreted, object-oriented, and general-purpose programming language.

It was created by Guido van Rossum and released in 1991.

Python is known for:

* Simple syntax
* Easy readability
* Large community support
* Cross-platform compatibility
* Extensive libraries and frameworks

---

# Why Learn Python?

Python is widely used in:

* Web Development
* Data Science
* Artificial Intelligence (AI)
* Machine Learning
* Automation
* Cybersecurity
* Software Development
* Cloud Computing

---

# First Python Program

```python
print("Hello World")
```

Output:

```python
Hello World
```

---

# Comments

Comments are used to explain code.

## Single-Line Comment

```python
# This is a comment
print("Hello")
```

## Multi-Line Comment

```python
"""
This is a
multi-line comment
"""
```

---

# Variables

Variables are used to store data.

```python
name = "Ram"
age = 22

print(name)
print(age)
```

Output:

```python
Ram
22
```

---

# Rules for Variable Names

✅ Valid

```python
name = "Ram"
_age = 22
user123 = "Admin"
```

❌ Invalid

```python
1name = "Ram"
user-name = "Admin"
class = "Python"
```

---

# Input from User

```python
name = input("Enter your name: ")

print(name)
```

Example:

```python
Enter your name: Ram
Ram
```

---

# Output

```python
name = "Ram"

print(name)
```

---

# Multiple Variables

```python
x, y, z = 10, 20, 30

print(x, y, z)
```

Output:

```python
10 20 30
```

---

# Data Types

## Integer

```python
age = 22
```

## Float

```python
price = 99.99
```

## String

```python
name = "Ram"
```

## Boolean

```python
is_active = True
```

---

# Type Checking

```python
name = "Ram"

print(type(name))
```

Output:

```python
<class 'str'>
```

---

# Type Conversion

```python
num = "10"

print(int(num))
```

Output:

```python
10
```

---

# Operators

## Arithmetic Operators

| Operator | Meaning        |
| -------- | -------------- |
| +        | Addition       |
| -        | Subtraction    |
| *        | Multiplication |
| /        | Division       |
| //       | Floor Division |
| %        | Modulus        |
| **       | Power          |

Example:

```python
a = 10
b = 3

print(a + b)
print(a % b)
print(a ** b)
```

---

# Comparison Operators

| Operator | Meaning            |
| -------- | ------------------ |
| ==       | Equal              |
| !=       | Not Equal          |
| >        | Greater Than       |
| <        | Less Than          |
| >=       | Greater Than Equal |
| <=       | Less Than Equal    |

Example:

```python
print(10 > 5)
```

Output:

```python
True
```

---

# Logical Operators

| Operator | Meaning              |
| -------- | -------------------- |
| and      | Both conditions True |
| or       | Any condition True   |
| not      | Reverse result       |

Example:

```python
print(True and False)
```

Output:

```python
False
```

---

# Conditional Statements

## if

```python
age = 18

if age >= 18:
    print("Adult")
```

---

## if-else

```python
age = 15

if age >= 18:
    print("Adult")
else:
    print("Minor")
```

---

## if-elif-else

```python
marks = 80

if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
else:
    print("C")
```

---

# Loops

## for Loop

```python
for i in range(5):
    print(i)
```

Output:

```python
0
1
2
3
4
```

---

## while Loop

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

---

# Loop Control Statements

## break

```python
for i in range(10):
    if i == 5:
        break

    print(i)
```

---

## continue

```python
for i in range(5):
    if i == 2:
        continue

    print(i)
```

Output:

```python
0
1
3
4
```

---

# Functions

```python
def greet():
    print("Hello")

greet()
```

Output:

```python
Hello
```

---

# Function with Parameters

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Output:

```python
30
```

---

# Collections

## List

```python
fruits = ["apple", "banana", "mango"]
```

## Tuple

```python
fruits = ("apple", "banana", "mango")
```

## Set

```python
fruits = {"apple", "banana", "mango"}
```

## Dictionary

```python
student = {
    "name": "Ram",
    "age": 22
}
```

---

# Exception Handling

```python
try:
    num = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:

```python
Cannot divide by zero
```

---

# Importing Modules

```python
import math

print(math.sqrt(25))
```

Output:

```python
5.0
```

---

# String Operations

```python
name = "Python"

print(name.upper())
print(name.lower())
print(len(name))
```

Output:

```python
PYTHON
python
6
```

---

# List Operations

```python
numbers = [1, 2, 3]

numbers.append(4)

print(numbers)
```

Output:

```python
[1, 2, 3, 4]
```

---

# File Handling

## Write File

```python
with open("test.txt", "w") as file:
    file.write("Hello World")
```

## Read File

```python
with open("test.txt", "r") as file:
    print(file.read())
```

---

# OOP Example

```python
class Student:

    def __init__(self, name):
        self.name = name

    def show(self):
        print(self.name)

s1 = Student("Ram")

s1.show()
```

Output:

```python
Ram
```

---

# Python Keywords

Some important keywords:

```python
if
else
elif
for
while
break
continue
def
class
return
try
except
import
pass
lambda
True
False
None
```

---

# Most Asked Interview Questions

### What is Python?

Python is a high-level, interpreted, object-oriented programming language known for its simplicity and readability.

### Is Python Compiled or Interpreted?

Python is primarily an interpreted language, though it compiles source code to bytecode before execution.

### Difference Between List and Tuple?

| List    | Tuple     |
| ------- | --------- |
| Mutable | Immutable |
| []      | ()        |

### What is PEP 8?

PEP 8 is the official style guide for writing clean and readable Python code.

---

# Quick Revision

```python
print()

input()

type()

int()
float()
str()

if
elif
else

for
while

break
continue

def

list
tuple
set
dict

try
except

class
```

### One-Line Definition

Python is a simple, powerful, and versatile programming language used for web development, automation, data science, AI, machine learning, and software development.
