# Python If-Else Notes

## What is If-Else?

`if-else` is a decision-making statement in Python.

It allows a program to execute different blocks of code based on whether a condition is True or False.

### Real-Life Example

```text
If it is raining:
    Take an umbrella
Else:
    Go outside normally
```

Similarly, in programming:

```python
age = 18

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")
```

Output:

```python
You can vote
```

---

# Why Use If-Else?

* Make decisions
* Control program flow
* Validate input
* Handle different scenarios

---

# 1. Simple if Statement

Executes code only if the condition is True.

## Syntax

```python
if condition:
    statement
```

## Example

```python
age = 20

if age >= 18:
    print("Eligible to vote")
```

Output:

```python
Eligible to vote
```

---

# 2. if-else Statement

Executes one block if the condition is True and another block if it is False.

## Syntax

```python
if condition:
    statement1
else:
    statement2
```

## Example

```python
age = 16

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
```

Output:

```python
Not eligible to vote
```

---

# 3. if-elif-else Statement

Used when there are multiple conditions.

## Syntax

```python
if condition1:
    statement
elif condition2:
    statement
elif condition3:
    statement
else:
    statement
```

## Example

```python
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")
```

Output:

```python
Grade B
```

---

# Comparison Operators

Used to compare values.

| Operator | Meaning                  |
| -------- | ------------------------ |
| ==       | Equal to                 |
| !=       | Not equal to             |
| >        | Greater than             |
| <        | Less than                |
| >=       | Greater than or equal to |
| <=       | Less than or equal to    |

## Example

```python
x = 10

if x == 10:
    print("Equal")
```

Output:

```python
Equal
```

---

# Logical Operators

Used to combine conditions.

| Operator | Meaning                             |
| -------- | ----------------------------------- |
| and      | Both conditions must be True        |
| or       | At least one condition must be True |
| not      | Reverses the result                 |

---

## and Example

```python
age = 20
citizen = True

if age >= 18 and citizen:
    print("Can vote")
```

Output:

```python
Can vote
```

---

## or Example

```python
age = 16
special_permission = True

if age >= 18 or special_permission:
    print("Allowed")
```

Output:

```python
Allowed
```

---

## not Example

```python
logged_in = False

if not logged_in:
    print("Please login")
```

Output:

```python
Please login
```

---

# Nested If

An if statement inside another if statement.

## Example

```python
age = 25

if age >= 18:

    if age >= 21:
        print("Can drive and drink")
```

Output:

```python
Can drive and drink
```

---

# Ternary Operator (Short If-Else)

Used for simple conditions in one line.

## Syntax

```python
value_if_true if condition else value_if_false
```

## Example

```python
age = 20

result = "Adult" if age >= 18 else "Minor"

print(result)
```

Output:

```python
Adult
```

---

# Checking Even or Odd

```python
num = 8

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
```

Output:

```python
Even
```

---

# Positive, Negative, or Zero

```python
num = -5

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
```

Output:

```python
Negative
```

---

# Find Largest Number

```python
a = 10
b = 20

if a > b:
    print(a)
else:
    print(b)
```

Output:

```python
20
```

---

# Membership Operator with If

## Example

```python
fruits = ["apple", "banana", "mango"]

if "banana" in fruits:
    print("Found")
```

Output:

```python
Found
```

---

# Common Mistakes

## Missing Colon

Wrong:

```python
if age > 18
    print("Adult")
```

Correct:

```python
if age > 18:
    print("Adult")
```

---

## Incorrect Indentation

Wrong:

```python
if age > 18:
print("Adult")
```

Correct:

```python
if age > 18:
    print("Adult")
```

---

# Interview Questions

## What is If Statement?

An if statement is used to execute a block of code only when a condition evaluates to True.

---

## Difference Between if and if-else

| if                                   | if-else                           |
| ------------------------------------ | --------------------------------- |
| Executes only when condition is True | Handles both True and False cases |
| One block                            | Two blocks                        |

---

## Difference Between if-elif-else and Nested if

| if-elif-else                           | Nested if                           |
| -------------------------------------- | ----------------------------------- |
| Checks multiple independent conditions | Checks conditions inside conditions |
| Easier to read                         | Can become complex                  |

---

# Quick Revision

```python
# if
if condition:
    pass

# if-else
if condition:
    pass
else:
    pass

# if-elif-else
if condition:
    pass
elif condition:
    pass
else:
    pass

# Logical Operators
and
or
not

# Membership
in
not in

# Ternary Operator
value_if_true if condition else value_if_false
```

### One-Line Definition

The `if-else` statement is a conditional control structure used to make decisions and execute different blocks of code based on whether a condition is True or False.
