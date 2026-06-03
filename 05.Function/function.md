# Python Functions Notes

## What is a Function?

A function is a reusable block of code that performs a specific task.

Functions help us:

* Avoid code repetition
* Improve code readability
* Make code reusable
* Simplify maintenance

---

# Why Use Functions?

Without Functions:

```python
a = 10
b = 20
print(a + b)

x = 30
y = 40
print(x + y)
```

The same logic is repeated.

Using Functions:

```python
def add(a, b):
    return a + b

print(add(10, 20))
print(add(30, 40))
```

Output:

```python
30
70
```

---

# Function Syntax

```python
def function_name(parameters):
    # Function body
    return value
```

Example:

```python
def greet():
    print("Hello World")

greet()
```

Output:

```python
Hello World
```

---

# Parts of a Function

```python
def add(a, b):
    return a + b
```

### Breakdown

* `def` → Keyword to define a function
* `add` → Function name
* `a, b` → Parameters
* `return` → Sends value back to caller

---

# Function with Parameters

Parameters are values accepted by a function.

```python
def greet(name):
    print(f"Hello {name}")

greet("Ram")
```

Output:

```python
Hello Ram
```

---

# Function with Return Value

```python
def square(num):
    return num ** 2

result = square(5)

print(result)
```

Output:

```python
25
```

---

# Types of Functions

## 1. Built-in Functions

Functions already provided by Python.

Examples:

```python
print()
len()
sum()
max()
min()
type()
```

Example:

```python
numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))
```

Output:

```python
3
60
```

---

## 2. User-Defined Functions

Functions created by programmers.

```python
def multiply(a, b):
    return a * b

print(multiply(5, 4))
```

Output:

```python
20
```

---

# Types of Arguments

## 1. Positional Arguments

Arguments are passed according to position.

```python
def student(name, age):
    print(name, age)

student("Ram", 22)
```

Output:

```python
Ram 22
```

---

## 2. Keyword Arguments

Arguments are passed using parameter names.

```python
def student(name, age):
    print(name, age)

student(age=22, name="Ram")
```

Output:

```python
Ram 22
```

---

## 3. Default Arguments

Default values are assigned to parameters.

```python
def greet(name="Guest"):
    print(f"Hello {name}")

greet()
greet("Ram")
```

Output:

```python
Hello Guest
Hello Ram
```

---

## 4. Variable-Length Arguments (*args)

Used when the number of arguments is unknown.

```python
def add(*args):
    return sum(args)

print(add(1, 2, 3, 4))
```

Output:

```python
10
```

---

## 5. Keyword Variable-Length Arguments (**kwargs)

Accepts multiple keyword arguments.

```python
def user_info(**kwargs):
    print(kwargs)

user_info(name="Ram", age=22)
```

Output:

```python
{'name': 'Ram', 'age': 22}
```

---

# Lambda Functions

A lambda function is a small anonymous function.

Syntax:

```python
lambda arguments: expression
```

Example:

```python
square = lambda x: x ** 2

print(square(5))
```

Output:

```python
25
```

---

# Recursive Functions

A function calling itself is called recursion.

Example:

```python
def factorial(n):

    if n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

Output:

```python
120
```

---

# Scope of Variables

## Local Variable

Accessible only inside the function.

```python
def demo():
    x = 10
    print(x)

demo()
```

Output:

```python
10
```

---

## Global Variable

Accessible throughout the program.

```python
x = 100

def demo():
    print(x)

demo()
```

Output:

```python
100
```

---

# Docstring

Used to describe a function.

```python
def add(a, b):
    """
    Returns the sum of two numbers.
    """
    return a + b

print(add.__doc__)
```

Output:

```python
Returns the sum of two numbers.
```

---

# map() Function

Applies a function to each item.

```python
numbers = [1, 2, 3, 4]

result = list(map(lambda x: x * 2, numbers))

print(result)
```

Output:

```python
[2, 4, 6, 8]
```

---

# filter() Function

Filters elements based on a condition.

```python
numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)
```

Output:

```python
[2, 4, 6]
```

---

# reduce() Function

Reduces a sequence to a single value.

```python
from functools import reduce

result = reduce(lambda x, y: x + y, [1, 2, 3, 4])

print(result)
```

Output:

```python
10
```

---

# Interview Questions

## What is a Function?

A function is a reusable block of code that performs a specific task and can be called whenever needed.

---

## Difference Between Parameter and Argument

| Parameter                       | Argument                        |
| ------------------------------- | ------------------------------- |
| Variable in function definition | Actual value passed to function |
| `def add(a, b)`                 | `add(10, 20)`                   |

---

## Difference Between *args and **kwargs

| *args                       | **kwargs                 |
| --------------------------- | ------------------------ |
| Stores positional arguments | Stores keyword arguments |
| Tuple                       | Dictionary               |

Example:

```python
def demo(*args, **kwargs):
    print(args)
    print(kwargs)

demo(1, 2, 3, name="Ram")
```

Output:

```python
(1, 2, 3)
{'name': 'Ram'}
```

---

# Quick Revision

```python
# Function
def func():
    pass

# Return
return value

# Lambda
lambda x: x + 1

# Variable Arguments
*args

# Keyword Arguments
**kwargs

# Recursion
function() -> function()

# Higher Order Functions
map()
filter()
reduce()
```

### One-Line Definition

A function is a reusable block of code that performs a specific task, improves code reusability, and reduces duplication.
