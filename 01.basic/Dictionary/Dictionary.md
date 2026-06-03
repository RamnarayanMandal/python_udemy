# Python Dictionary Notes

## What is a Dictionary?

A **Dictionary** is a built-in data structure in Python that stores data in **key-value pairs**.

Dictionary properties:

* Stores data as `key : value`
* Mutable (can be modified)
* Ordered (Python 3.7+)
* Does not allow duplicate keys
* Allows duplicate values

---

# Creating a Dictionary

## Example

```python
student = {
    "name": "Ram",
    "age": 22,
    "city": "Patna"
}

print(student)
```

Output:

```python
{
    'name': 'Ram',
    'age': 22,
    'city': 'Patna'
}
```

---

# Dictionary Syntax

```python
dictionary = {
    key1: value1,
    key2: value2
}
```

Example:

```python
person = {
    "name": "Alice",
    "age": 25
}
```

---

# Accessing Values

## Using Key

```python
student = {
    "name": "Ram",
    "age": 22
}

print(student["name"])
```

Output:

```python
Ram
```

---

## Using get()

Safer way to access values.

```python
student = {
    "name": "Ram"
}

print(student.get("name"))
print(student.get("age"))
```

Output:

```python
Ram
None
```

### Advantage

Using `[]`:

```python
print(student["age"])
```

Raises:

```python
KeyError
```

Using `get()`:

```python
print(student.get("age"))
```

Returns:

```python
None
```

---

# Adding New Key-Value Pairs

```python
student = {
    "name": "Ram"
}

student["age"] = 22

print(student)
```

Output:

```python
{
    'name': 'Ram',
    'age': 22
}
```

---

# Updating Values

```python
student = {
    "name": "Ram",
    "age": 22
}

student["age"] = 23

print(student)
```

Output:

```python
{
    'name': 'Ram',
    'age': 23
}
```

---

# Removing Items

## pop()

Removes a specific key.

```python
student = {
    "name": "Ram",
    "age": 22
}

student.pop("age")

print(student)
```

Output:

```python
{'name': 'Ram'}
```

---

## popitem()

Removes the last inserted item.

```python
student = {
    "name": "Ram",
    "age": 22
}

student.popitem()

print(student)
```

Output:

```python
{'name': 'Ram'}
```

---

## del

```python
student = {
    "name": "Ram",
    "age": 22
}

del student["age"]

print(student)
```

Output:

```python
{'name': 'Ram'}
```

---

## clear()

Removes all items.

```python
student = {
    "name": "Ram",
    "age": 22
}

student.clear()

print(student)
```

Output:

```python
{}
```

---

# Dictionary Methods

## keys()

Returns all keys.

```python
student = {
    "name": "Ram",
    "age": 22
}

print(student.keys())
```

Output:

```python
dict_keys(['name', 'age'])
```

---

## values()

Returns all values.

```python
print(student.values())
```

Output:

```python
dict_values(['Ram', 22])
```

---

## items()

Returns key-value pairs.

```python
print(student.items())
```

Output:

```python
dict_items([
('name', 'Ram'),
('age', 22)
])
```

---

# Looping Through Dictionary

## Loop Through Keys

```python
student = {
    "name": "Ram",
    "age": 22
}

for key in student:
    print(key)
```

Output:

```python
name
age
```

---

## Loop Through Values

```python
for value in student.values():
    print(value)
```

Output:

```python
Ram
22
```

---

## Loop Through Key-Value Pairs

```python
for key, value in student.items():
    print(key, value)
```

Output:

```python
name Ram
age 22
```

---

# Dictionary Comprehension

Creates a dictionary in one line.

```python
squares = {
    x: x**2
    for x in range(5)
}

print(squares)
```

Output:

```python
{
0:0,
1:1,
2:4,
3:9,
4:16
}
```

---

# Nested Dictionary

Dictionary inside another dictionary.

```python
students = {
    "student1": {
        "name": "Ram",
        "age": 22
    },

    "student2": {
        "name": "Shyam",
        "age": 23
    }
}

print(students["student1"]["name"])
```

Output:

```python
Ram
```

---

# copy()

Creates a copy of a dictionary.

```python
student = {
    "name": "Ram",
    "age": 22
}

new_student = student.copy()

print(new_student)
```

Output:

```python
{
'name': 'Ram',
'age': 22
}
```

---

# update()

Updates dictionary values.

```python
student = {
    "name": "Ram"
}

student.update({
    "age": 22
})

print(student)
```

Output:

```python
{
'name': 'Ram',
'age': 22
}
```

---

# Length of Dictionary

```python
student = {
    "name": "Ram",
    "age": 22
}

print(len(student))
```

Output:

```python
2
```

---

# Membership Operators

Checks keys, not values.

```python
student = {
    "name": "Ram",
    "age": 22
}

print("name" in student)
print("city" not in student)
```

Output:

```python
True
True
```

---

# Common Dictionary Methods

| Method    | Purpose                |
| --------- | ---------------------- |
| get()     | Get value safely       |
| keys()    | Return all keys        |
| values()  | Return all values      |
| items()   | Return key-value pairs |
| pop()     | Remove specific key    |
| popitem() | Remove last item       |
| update()  | Update dictionary      |
| clear()   | Remove all items       |
| copy()    | Copy dictionary        |

---

# Dictionary vs List

| Dictionary           | List              |
| -------------------- | ----------------- |
| Uses key-value pairs | Uses indexes      |
| Access by key        | Access by index   |
| Uses {}              | Uses []           |
| Faster lookup        | Sequential lookup |

Example:

```python
student = {
    "name": "Ram"
}

fruits = [
    "apple",
    "banana"
]
```

---

# Interview Questions

## What is a Dictionary?

A dictionary is a mutable collection that stores data in key-value pairs.

---

## Can Dictionary Keys Be Duplicated?

No.

Example:

```python
data = {
    "name": "Ram",
    "name": "Shyam"
}

print(data)
```

Output:

```python
{
'name': 'Shyam'
}
```

The last value overwrites the previous one.

---

## Difference Between get() and []?

| get()                         | []              |
| ----------------------------- | --------------- |
| Returns None if key not found | Raises KeyError |
| Safer                         | Less safe       |

Example:

```python
student.get("city")
```

returns:

```python
None
```

while:

```python
student["city"]
```

raises:

```python
KeyError
```

---

# Quick Revision

```python
dict()

get()

keys()

values()

items()

update()

pop()

popitem()

clear()

copy()

len()

in

not in
```

### One-Line Definition

A Dictionary is a mutable, ordered collection in Python that stores data as key-value pairs and provides fast access to values using keys.
