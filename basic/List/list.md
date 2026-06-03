# Python List Notes

## What is a List?

A **List** is a built-in data structure in Python used to store multiple items in a single variable.

Lists are:

* Ordered
* Mutable (changeable)
* Allow duplicate values
* Can store different data types

---

# Creating a List

## Example

```python
fruits = ["apple", "banana", "mango"]

print(fruits)
```

Output:

```python
['apple', 'banana', 'mango']
```

---

# List Characteristics

```python
data = [10, "Ram", 3.14, True]
```

Lists can store multiple data types together.

---

# Accessing Elements

Lists use indexing.

```python
fruits = ["apple", "banana", "mango"]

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
fruits = ["apple", "banana", "mango"]

print(fruits[-1])
print(fruits[-2])
```

Output:

```python
mango
banana
```

---

# List Slicing

Syntax:

```python
list[start:stop:step]
```

Example:

```python
numbers = [1, 2, 3, 4, 5]

print(numbers[1:4])
```

Output:

```python
[2, 3, 4]
```

---

## Reverse List

```python
numbers = [1, 2, 3, 4, 5]

print(numbers[::-1])
```

Output:

```python
[5, 4, 3, 2, 1]
```

---

# Modifying List Elements

```python
fruits = ["apple", "banana", "mango"]

fruits[1] = "orange"

print(fruits)
```

Output:

```python
['apple', 'orange', 'mango']
```

---

# Adding Elements

## append()

Adds one element at the end.

```python
fruits = ["apple", "banana"]

fruits.append("mango")

print(fruits)
```

Output:

```python
['apple', 'banana', 'mango']
```

---

## insert()

Adds an element at a specific position.

```python
fruits = ["apple", "banana"]

fruits.insert(1, "orange")

print(fruits)
```

Output:

```python
['apple', 'orange', 'banana']
```

---

## extend()

Adds multiple elements.

```python
numbers = [1, 2, 3]

numbers.extend([4, 5, 6])

print(numbers)
```

Output:

```python
[1, 2, 3, 4, 5, 6]
```

---

# Removing Elements

## remove()

Removes a specific value.

```python
fruits = ["apple", "banana", "mango"]

fruits.remove("banana")

print(fruits)
```

Output:

```python
['apple', 'mango']
```

---

## pop()

Removes element by index.

```python
numbers = [10, 20, 30]

numbers.pop()

print(numbers)
```

Output:

```python
[10, 20]
```

---

## pop(index)

```python
numbers = [10, 20, 30]

numbers.pop(1)

print(numbers)
```

Output:

```python
[10, 30]
```

---

## del

```python
numbers = [1, 2, 3, 4]

del numbers[2]

print(numbers)
```

Output:

```python
[1, 2, 4]
```

---

## clear()

Removes all elements.

```python
numbers = [1, 2, 3]

numbers.clear()

print(numbers)
```

Output:

```python
[]
```

---

# Searching in List

## index()

Returns index position.

```python
fruits = ["apple", "banana", "mango"]

print(fruits.index("banana"))
```

Output:

```python
1
```

---

## count()

Counts occurrences.

```python
numbers = [1, 2, 2, 3, 2]

print(numbers.count(2))
```

Output:

```python
3
```

---

# Sorting Lists

## sort()

Ascending order.

```python
numbers = [5, 2, 8, 1]

numbers.sort()

print(numbers)
```

Output:

```python
[1, 2, 5, 8]
```

---

## Descending Order

```python
numbers = [5, 2, 8, 1]

numbers.sort(reverse=True)

print(numbers)
```

Output:

```python
[8, 5, 2, 1]
```

---

# sorted()

Returns a new sorted list.

```python
numbers = [5, 2, 8, 1]

new_list = sorted(numbers)

print(new_list)
```

Output:

```python
[1, 2, 5, 8]
```

---

# Reverse List

## reverse()

```python
numbers = [1, 2, 3]

numbers.reverse()

print(numbers)
```

Output:

```python
[3, 2, 1]
```

---

# Copying Lists

## copy()

```python
list1 = [1, 2, 3]

list2 = list1.copy()

print(list2)
```

Output:

```python
[1, 2, 3]
```

---

# List Length

```python
numbers = [1, 2, 3, 4]

print(len(numbers))
```

Output:

```python
4
```

---

# Membership Operators

```python
fruits = ["apple", "banana"]

print("banana" in fruits)
print("mango" not in fruits)
```

Output:

```python
True
True
```

---

# Nested Lists

```python
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

print(matrix[1][0])
```

Output:

```python
3
```

---

# List Comprehension

```python
squares = [x**2 for x in range(5)]

print(squares)
```

Output:

```python
[0, 1, 4, 9, 16]
```

---

# Common List Functions

| Function  | Purpose            |
| --------- | ------------------ |
| append()  | Add one item       |
| insert()  | Add at position    |
| extend()  | Add multiple items |
| remove()  | Remove by value    |
| pop()     | Remove by index    |
| clear()   | Remove all items   |
| index()   | Find index         |
| count()   | Count occurrences  |
| sort()    | Sort list          |
| reverse() | Reverse list       |
| copy()    | Copy list          |
| len()     | Length of list     |

---

# List vs Tuple

| List         | Tuple         |
| ------------ | ------------- |
| Mutable      | Immutable     |
| Uses []      | Uses ()       |
| Slower       | Faster        |
| More methods | Fewer methods |

Example:

```python
my_list = [1, 2, 3]

my_tuple = (1, 2, 3)
```

---

# Interview Questions

## What is a List?

A list is an ordered, mutable collection that can store multiple items and allows duplicate values.

---

## Why is a List Mutable?

Because elements can be added, removed, or modified after creation.

Example:

```python
numbers = [1, 2, 3]

numbers[0] = 100
```

---

## Difference Between append() and extend()

| append()                           | extend()                        |
| ---------------------------------- | ------------------------------- |
| Adds one item                      | Adds multiple items             |
| List becomes nested if list passed | Elements are added individually |

Example:

```python
a = [1, 2]

a.append([3, 4])

print(a)
```

Output:

```python
[1, 2, [3, 4]]
```

Example:

```python
a = [1, 2]

a.extend([3, 4])

print(a)
```

Output:

```python
[1, 2, 3, 4]
```

---

# Quick Revision

```python
append()

insert()

extend()

remove()

pop()

clear()

index()

count()

sort()

reverse()

copy()

len()

in

not in
```

### One-Line Definition

A List is an ordered, mutable collection in Python that can store multiple values, allows duplicates, and provides powerful methods for data manipulation.
