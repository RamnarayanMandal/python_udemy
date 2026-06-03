# Python Tuple Notes

## What is a Tuple?

A **Tuple** is a built-in data structure in Python used to store multiple items in a single variable.

Tuple properties:

* Ordered
* Immutable (cannot be changed after creation)
* Allows duplicate values
* Can store different data types
* Faster than lists

---

# Creating a Tuple

## Example

```python
fruits = ("apple", "banana", "mango")

print(fruits)
```

Output:

```python
('apple', 'banana', 'mango')
```

---

# Tuple Characteristics

```python
data = (10, "Ram", 3.14, True)

print(data)
```

Output:

```python
(10, 'Ram', 3.14, True)
```

A tuple can store multiple data types.

---

# Accessing Tuple Elements

Tuples use indexing.

```python
fruits = ("apple", "banana", "mango")

print(fruits[0])
print(fruits[1])
print(fruits[2])
```

Output:

```python
apple
banana
mango
```

---

# Negative Indexing

```python
fruits = ("apple", "banana", "mango")

print(fruits[-1])
```

Output:

```python
mango
```

---

# Tuple Slicing

Syntax:

```python
tuple[start:stop:step]
```

Example:

```python
numbers = (1, 2, 3, 4, 5)

print(numbers[1:4])
```

Output:

```python
(2, 3, 4)
```

---

# Immutability

Tuples cannot be modified.

```python
fruits = ("apple", "banana", "mango")

fruits[0] = "orange"
```

Output:

```python
TypeError:
'tuple' object does not support item assignment
```

---

# Single Element Tuple

Wrong:

```python
t = (10)

print(type(t))
```

Output:

```python
<class 'int'>
```

Correct:

```python
t = (10,)

print(type(t))
```

Output:

```python
<class 'tuple'>
```

The comma is mandatory.

---

# Tuple Packing

Packing means storing multiple values in a tuple.

```python
student = ("Ram", 22, "Patna")

print(student)
```

Output:

```python
('Ram', 22, 'Patna')
```

---

# Tuple Unpacking

Unpacking means extracting values.

```python
student = ("Ram", 22, "Patna")

name, age, city = student

print(name)
print(age)
print(city)
```

Output:

```python
Ram
22
Patna
```

---

# Tuple Methods

Tuples have only two built-in methods.

## count()

Counts occurrences of a value.

```python
numbers = (1, 2, 2, 3, 2)

print(numbers.count(2))
```

Output:

```python
3
```

---

## index()

Returns the position of a value.

```python
fruits = ("apple", "banana", "mango")

print(fruits.index("banana"))
```

Output:

```python
1
```

---

# Length of Tuple

```python
numbers = (10, 20, 30)

print(len(numbers))
```

Output:

```python
3
```

---

# Membership Operators

```python
fruits = ("apple", "banana", "mango")

print("banana" in fruits)
print("orange" not in fruits)
```

Output:

```python
True
True
```

---

# Looping Through a Tuple

```python
fruits = ("apple", "banana", "mango")

for fruit in fruits:
    print(fruit)
```

Output:

```python
apple
banana
mango
```

---

# Nested Tuple

```python
data = (
    (1, 2),
    (3, 4),
    (5, 6)
)

print(data[1][0])
```

Output:

```python
3
```

---

# Converting Tuple to List

Since tuples are immutable, convert them to a list for modifications.

```python
fruits = ("apple", "banana", "mango")

temp = list(fruits)

temp.append("orange")

fruits = tuple(temp)

print(fruits)
```

Output:

```python
('apple', 'banana', 'mango', 'orange')
```

---

# Advantages of Tuple

### 1. Faster Performance

Tuples are generally faster than lists.

### 2. Data Protection

Since tuples are immutable, data cannot be accidentally changed.

### 3. Less Memory Usage

Tuples consume less memory compared to lists.

---

# Tuple vs List

| Tuple          | List            |
| -------------- | --------------- |
| Immutable      | Mutable         |
| Uses ()        | Uses []         |
| Faster         | Slightly slower |
| Less memory    | More memory     |
| Only 2 methods | Many methods    |

Example:

```python
my_tuple = (1, 2, 3)

my_list = [1, 2, 3]
```

---

# Common Built-in Functions

```python
numbers = (10, 20, 30)
```

### len()

```python
print(len(numbers))
```

Output:

```python
3
```

### min()

```python
print(min(numbers))
```

Output:

```python
10
```

### max()

```python
print(max(numbers))
```

Output:

```python
30
```

### sum()

```python
print(sum(numbers))
```

Output:

```python
60
```

---

# Interview Questions

## What is a Tuple?

A tuple is an ordered, immutable collection that can store multiple values and allows duplicate elements.

---

## Why Use Tuples?

* Data safety
* Better performance
* Less memory usage

---

## Difference Between Tuple and List?

| Tuple      | List         |
| ---------- | ------------ |
| Immutable  | Mutable      |
| ()         | []           |
| Faster     | Slower       |
| Fixed data | Dynamic data |

---

## Why Does a Single Element Tuple Need a Comma?

Without a comma, Python treats it as a normal value instead of a tuple.

```python
x = (10,)
```

is a tuple.

```python
x = (10)
```

is an integer.

---

# Quick Revision

```python
()

tuple()

count()

index()

len()

min()

max()

sum()

in

not in
```

### One-Line Definition

A Tuple is an ordered, immutable collection in Python that can store multiple values, allows duplicates, and provides fast and memory-efficient data storage.
