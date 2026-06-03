# Python Data Types Notes

## What is a Data Type?

A **Data Type** defines the type of value a variable can store.

In simple words:

> Data types tell Python what kind of data is being stored and what operations can be performed on that data.

---

# Why are Data Types Important?

* Memory management
* Data validation
* Performing correct operations
* Improving program efficiency

Example:

```python
age = 22        # Integer
name = "Ram"    # String
salary = 50000.50  # Float
```

---

# Types of Data Types in Python

Python data types are mainly divided into:

1. Numeric Types
2. Sequence Types
3. Set Types
4. Mapping Type
5. Boolean Type
6. Binary Types
7. None Type

---

# 1. Numeric Data Types

Used to store numerical values.

## int (Integer)

Stores whole numbers.

```python
age = 22

print(age)
print(type(age))
```

Output:

```python
22
<class 'int'>
```

Examples:

```python
x = 10
y = -50
z = 0
```

---

## float

Stores decimal numbers.

```python
salary = 50000.75

print(type(salary))
```

Output:

```python
<class 'float'>
```

Examples:

```python
pi = 3.14
price = 99.99
```

---

## complex

Stores complex numbers.

```python
num = 3 + 4j

print(type(num))
```

Output:

```python
<class 'complex'>
```

Example:

```python
a = 5 + 2j
```

---

# 2. Sequence Data Types

Sequence means a collection of items arranged in order.

---

## str (String)

Stores text data.

```python
name = "Ram"

print(type(name))
```

Output:

```python
<class 'str'>
```

Examples:

```python
"Hello"
'Python'
```

---

## list

Ordered and mutable collection.

```python
fruits = ["apple", "banana", "mango"]

print(type(fruits))
```

Output:

```python
<class 'list'>
```

Features:

* Ordered
* Mutable
* Duplicate values allowed

---

## tuple

Ordered and immutable collection.

```python
numbers = (1, 2, 3)

print(type(numbers))
```

Output:

```python
<class 'tuple'>
```

Features:

* Ordered
* Immutable
* Duplicate values allowed

---

## range

Represents a sequence of numbers.

```python
nums = range(5)

print(nums)
```

Output:

```python
range(0, 5)
```

Example:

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

# 3. Set Data Types

Used to store unique values.

---

## set

```python
numbers = {1, 2, 3, 4}

print(type(numbers))
```

Output:

```python
<class 'set'>
```

Features:

* Unordered
* Mutable
* No duplicates

---

## frozenset

Immutable version of a set.

```python
numbers = frozenset([1, 2, 3])

print(type(numbers))
```

Output:

```python
<class 'frozenset'>
```

---

# 4. Mapping Data Type

---

## dict (Dictionary)

Stores data as key-value pairs.

```python
student = {
    "name": "Ram",
    "age": 22
}

print(type(student))
```

Output:

```python
<class 'dict'>
```

Features:

* Key-value structure
* Mutable
* Unique keys

---

# 5. Boolean Data Type

Stores True or False.

```python
is_logged_in = True

print(type(is_logged_in))
```

Output:

```python
<class 'bool'>
```

Examples:

```python
True
False
```

Used in:

```python
if True:
    print("Welcome")
```

---

# 6. Binary Data Types

Used to store binary data.

---

## bytes

Immutable binary data.

```python
data = b"hello"

print(type(data))
```

Output:

```python
<class 'bytes'>
```

---

## bytearray

Mutable binary data.

```python
data = bytearray(5)

print(type(data))
```

Output:

```python
<class 'bytearray'>
```

---

## memoryview

Provides memory access without copying data.

```python
data = memoryview(bytes(5))

print(type(data))
```

Output:

```python
<class 'memoryview'>
```

---

# 7. None Type

Represents the absence of a value.

```python
x = None

print(type(x))
```

Output:

```python
<class 'NoneType'>
```

Example:

```python
user = None
```

---

# Checking Data Types

## type()

Used to check the type of a variable.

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

Convert one data type into another.

---

## int()

```python
num = int("10")

print(num)
```

Output:

```python
10
```

---

## float()

```python
num = float("10.5")

print(num)
```

Output:

```python
10.5
```

---

## str()

```python
num = str(100)

print(type(num))
```

Output:

```python
<class 'str'>
```

---

## list()

```python
data = list((1, 2, 3))

print(data)
```

Output:

```python
[1, 2, 3]
```

---

# Mutable vs Immutable

## Mutable Data Types

Can be modified after creation.

Examples:

```python
list
dict
set
bytearray
```

---

## Immutable Data Types

Cannot be modified after creation.

Examples:

```python
int
float
str
tuple
frozenset
bytes
```

---

# Data Type Hierarchy

```text
Data Types
│
├── Numeric
│   ├── int
│   ├── float
│   └── complex
│
├── Sequence
│   ├── str
│   ├── list
│   ├── tuple
│   └── range
│
├── Set
│   ├── set
│   └── frozenset
│
├── Mapping
│   └── dict
│
├── Boolean
│   └── bool
│
├── Binary
│   ├── bytes
│   ├── bytearray
│   └── memoryview
│
└── None
    └── NoneType
```

---

# Interview Questions

## What is a Data Type?

A data type specifies the kind of value a variable can hold and determines the operations that can be performed on it.

---

## Difference Between List and Tuple

| List         | Tuple         |
| ------------ | ------------- |
| Mutable      | Immutable     |
| []           | ()            |
| More methods | Fewer methods |

---

## Difference Between Set and Dictionary

| Set                | Dictionary             |
| ------------------ | ---------------------- |
| Stores values only | Stores key-value pairs |
| `{1,2,3}`          | `{"a":1}`              |

---

## How to Check a Variable's Data Type?

```python
type(variable)
```

Example:

```python
print(type(100))
```

Output:

```python
<class 'int'>
```

---

# Quick Revision

```python
int
float
complex

str
list
tuple
range

set
frozenset

dict

bool

bytes
bytearray
memoryview

NoneType
```

### One-Line Definition

A **Data Type** is a classification that specifies what kind of value a variable stores and what operations can be performed on that value in Python.
