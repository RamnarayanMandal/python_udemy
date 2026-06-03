# Python Switch Statement Notes

## Does Python Have a Switch Statement?

Traditionally, Python **does not have a `switch` statement** like C, C++, Java, or JavaScript.

However, Python provides alternative ways to achieve switch-like behavior:

1. `if-elif-else`
2. Dictionary Mapping
3. `match-case` (Python 3.10+)

---

# 1. Using if-elif-else

This is the traditional way to handle multiple conditions.

### Example

```python
day = 3

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
else:
    print("Invalid Day")
```

Output:

```python
Wednesday
```

---

# Why Not Use Many if Statements?

Wrong:

```python
day = 2

if day == 1:
    print("Monday")

if day == 2:
    print("Tuesday")

if day == 3:
    print("Wednesday")
```

Python checks every condition.

Using `if-elif-else` stops checking after the first match.

---

# 2. Dictionary-Based Switch

A dictionary can act like a switch statement.

### Example

```python
day = 2

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday"
}

print(days.get(day, "Invalid Day"))
```

Output:

```python
Tuesday
```

### Benefits

* Faster lookup
* Cleaner code
* Easy to maintain

---

# 3. match-case (Python 3.10+)

Python 3.10 introduced `match-case`, which works similarly to a switch statement.

## Syntax

```python
match variable:
    case value1:
        statement
    case value2:
        statement
    case _:
        default_statement
```

---

## Example 1: Day of Week

```python
day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Day")
```

Output:

```python
Wednesday
```

---

## Example 2: Grade System

```python
grade = "A"

match grade:
    case "A":
        print("Excellent")
    case "B":
        print("Good")
    case "C":
        print("Average")
    case _:
        print("Fail")
```

Output:

```python
Excellent")
```

---

# Default Case

In Python `match-case`, `_` acts as the default case.

```python
number = 10

match number:
    case 1:
        print("One")
    case 2:
        print("Two")
    case _:
        print("Unknown")
```

Output:

```python
Unknown
```

---

# Multiple Values in One Case

```python
day = "Saturday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case _:
        print("Weekday")
```

Output:

```python
Weekend
```

---

# Match with Conditions

```python
age = 20

match age:
    case x if x >= 18:
        print("Adult")
    case _:
        print("Minor")
```

Output:

```python
Adult
```

---

# Real-World Example

### Menu Selection

```python
choice = 2

match choice:
    case 1:
        print("View Profile")
    case 2:
        print("Edit Profile")
    case 3:
        print("Logout")
    case _:
        print("Invalid Option")
```

Output:

```python
Edit Profile
```

---

# Difference: if-elif vs match-case

| if-elif-else                     | match-case                |
| -------------------------------- | ------------------------- |
| Available in all Python versions | Python 3.10+              |
| Best for complex conditions      | Best for pattern matching |
| Can become lengthy               | Cleaner syntax            |
| Uses conditions                  | Uses matching             |

---

# Interview Questions

## Does Python Have a Switch Statement?

Before Python 3.10, Python did not have a switch statement. Developers used `if-elif-else` or dictionaries. Python 3.10 introduced `match-case`, which provides switch-like functionality.

---

## What is match-case?

`match-case` is a pattern matching feature introduced in Python 3.10 that allows cleaner handling of multiple conditions, similar to a switch statement.

---

## What is the Default Case in Python Switch?

The underscore (`_`) acts as the default case.

Example:

```python
case _:
    print("Default")
```

---

# Quick Revision

```python
# if-elif-else
if condition:
    pass
elif condition:
    pass
else:
    pass

# Dictionary Switch
data = {
    key: value
}

# match-case
match variable:
    case value:
        pass
    case _:
        pass
```

### One-Line Definition

Python does not have a traditional switch statement, but similar behavior can be achieved using `if-elif-else`, dictionaries, or the `match-case` statement introduced in Python 3.10.
