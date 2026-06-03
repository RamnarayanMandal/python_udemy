# Python Set Notes

## What is a Set?

A **Set** is a built-in data structure in Python used to store multiple unique values.

Set properties:

* Unordered
* Mutable (can be modified)
* Does not allow duplicate values
* Stores only unique elements
* Faster lookup operations

---

# Creating a Set

## Example

```python
fruits = {"apple", "banana", "mango"}

print(fruits)
```

Output:

```python
{'apple', 'banana', 'mango'}
```

> Note: Order may vary because sets are unordered.

---

# Set Characteristics

```python
data = {10, "Ram", 3.14, True}

print(data)
```

A set can store different data types.

---

# Duplicate Values are Removed

```python
numbers = {1, 2, 2, 3, 3, 4}

print(numbers)
```

Output:

```python
{1, 2, 3, 4}
```

Sets automatically remove duplicates.

---

# Creating an Empty Set

Wrong:

```python
empty = {}

print(type(empty))
```

Output:

```python
<class 'dict'>
```

Correct:

```python
empty = set()

print(type(empty))
```

Output:

```python
<class 'set'>
```

---

# Adding Elements

## add()

Adds a single element.

```python
fruits = {"apple", "banana"}

fruits.add("mango")

print(fruits)
```

Output:

```python
{'apple', 'banana', 'mango'}
```

---

## update()

Adds multiple elements.

```python
numbers = {1, 2, 3}

numbers.update([4, 5, 6])

print(numbers)
```

Output:

```python
{1, 2, 3, 4, 5, 6}
```

---

# Removing Elements

## remove()

Removes an element.

```python
fruits = {"apple", "banana", "mango"}

fruits.remove("banana")

print(fruits)
```

Output:

```python
{'apple', 'mango'}
```

### Important

```python
fruits.remove("orange")
```

Raises:

```python
KeyError
```

---

## discard()

Safer than remove().

```python
fruits = {"apple", "banana"}

fruits.discard("orange")

print(fruits)
```

Output:

```python
{'apple', 'banana'}
```

No error occurs.

---

## pop()

Removes a random element.

```python
fruits = {"apple", "banana", "mango"}

fruits.pop()

print(fruits)
```

Output may vary:

```python
{'banana', 'mango'}
```

---

## clear()

Removes all elements.

```python
numbers = {1, 2, 3}

numbers.clear()

print(numbers)
```

Output:

```python
set()
```

---

# Looping Through a Set

```python
fruits = {"apple", "banana", "mango"}

for fruit in fruits:
    print(fruit)
```

Output order may vary.

---

# Membership Operators

```python
fruits = {"apple", "banana", "mango"}

print("banana" in fruits)
print("orange" not in fruits)
```

Output:

```python
True
True
```

---

# Length of Set

```python
numbers = {1, 2, 3, 4}

print(len(numbers))
```

Output:

```python
4
```

---

# Set Operations

These are the most important features of sets.

---

## Union (|)

Combines all unique elements.

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)
```

Output:

```python
{1, 2, 3, 4, 5}
```

---

## Intersection (&)

Returns common elements.

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a & b)
```

Output:

```python
{2, 3}
```

---

## Difference (-)

Returns elements present in the first set but not the second.

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a - b)
```

Output:

```python
{1}
```

---

## Symmetric Difference (^)

Returns elements present in either set but not both.

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a ^ b)
```

Output:

```python
{1, 4}
```

---

# Set Methods

## union()

```python
a = {1, 2}
b = {3, 4}

print(a.union(b))
```

Output:

```python
{1, 2, 3, 4}
```

---

## intersection()

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a.intersection(b))
```

Output:

```python
{2, 3}
```

---

## difference()

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a.difference(b))
```

Output:

```python
{1}
```

---

## issubset()

```python
a = {1, 2}
b = {1, 2, 3, 4}

print(a.issubset(b))
```

Output:

```python
True
```

---

## issuperset()

```python
a = {1, 2, 3, 4}
b = {1, 2}

print(a.issuperset(b))
```

Output:

```python
True
```

---

# Frozen Set

A frozen set is an immutable version of a set.

```python
nums = frozenset([1, 2, 3])

print(nums)
```

Output:

```python
frozenset({1, 2, 3})
```

Cannot be modified:

```python
nums.add(4)
```

Raises:

```python
AttributeError
```

---

# Set Comprehension

```python
squares = {x**2 for x in range(5)}

print(squares)
```

Output:

```python
{0, 1, 4, 9, 16}
```

---

# Set vs List

| Set                | List              |
| ------------------ | ----------------- |
| Uses {}            | Uses []           |
| Unordered          | Ordered           |
| Unique values only | Allows duplicates |
| Faster lookup      | Slower lookup     |
| No indexing        | Supports indexing |

---

# Set vs Tuple

| Set           | Tuple                    |
| ------------- | ------------------------ |
| Mutable       | Immutable                |
| Unordered     | Ordered                  |
| Unique values | Duplicate values allowed |
| Uses {}       | Uses ()                  |

---

# Interview Questions

## What is a Set?

A set is an unordered, mutable collection of unique elements.

---

## Why Use a Set?

* Remove duplicates
* Fast searching
* Mathematical set operations

---

## Difference Between remove() and discard()

| remove()                          | discard() |
| --------------------------------- | --------- |
| Raises KeyError if item not found | No error  |
| Less safe                         | Safer     |

Example:

```python
s = {1, 2, 3}

s.discard(10)
```

No error occurs.

---

## Can a Set Have Duplicate Values?

No.

```python
s = {1, 1, 1, 2}

print(s)
```

Output:

```python
{1, 2}
```

---

# Quick Revision

```python
set()

add()

update()

remove()

discard()

pop()

clear()

union()

intersection()

difference()

issubset()

issuperset()

len()

in

not in
```

### One-Line Definition

A Set is an unordered, mutable collection of unique elements in Python, commonly used for removing duplicates and performing mathematical set operations efficiently.
