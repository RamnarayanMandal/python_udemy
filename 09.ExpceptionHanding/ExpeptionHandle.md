### Exception Handling in Python

**Exception Handling** is used to prevent a program from crashing when an error occurs during execution.

Without exception handling:

```python
num = int(input("Enter a number: "))
print(10 / num)
```

If the user enters `0`, the program crashes:

```text
ZeroDivisionError: division by zero
```

---

## try-except

```python
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:

```text
Enter a number: 0
Cannot divide by zero
```

The program continues running instead of crashing.

---

## Your Example

```python
emp = ["ram", "shyam", "mohan"]

try:
    print(emp[3])
except KeyError:
    print("that value does not exist")

print("Hello babu")
```

### What happens?

`emp` is a list:

```python
["ram", "shyam", "mohan"]
```

Valid indexes:

```python
0 -> ram
1 -> shyam
2 -> mohan
```

You are trying:

```python
emp[3]
```

Index `3` does not exist.

Python raises:

```python
IndexError: list index out of range
```

But your `except` block catches:

```python
except KeyError:
```

So the exception is **not handled**, and the program crashes.

---

## Correct Version

```python
emp = ["ram", "shyam", "mohan"]

try:
    print(emp[3])
except IndexError:
    print("That index does not exist")

print("Hello babu")
```

Output:

```text
That index does not exist
Hello babu
```

---

## Multiple Exceptions

```python
try:
    num = int(input())
    print(10 / num)
except ValueError:
    print("Please enter a valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
```

---

## Generic Exception

```python
try:
    # risky code
    pass
except Exception as e:
    print("Error:", e)
```

Example:

```python
try:
    print(10 / 0)
except Exception as e:
    print("Error:", e)
```

Output:

```text
Error: division by zero
```

---

## else Block

Runs only if no exception occurs.

```python
try:
    print(10 / 2)
except ZeroDivisionError:
    print("Error")
else:
    print("Success")
```

Output:

```text
5.0
Success
```

---

## finally Block

Runs whether an exception occurs or not.

```python
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Error")
finally:
    print("Always executes")
```

Output:

```text
Error
Always executes
```

Common use:

* Closing database connections
* Closing files
* Releasing resources

---

## Interview Definition

> Exception Handling is a mechanism used to handle runtime errors gracefully so that the program can continue execution instead of terminating unexpectedly.

### Structure

```python
try:
    # code that may raise an exception
except SomeException:
    # handle exception
else:
    # runs if no exception
finally:
    # always runs
```

### Common Exceptions

| Exception           | Reason                              |
| ------------------- | ----------------------------------- |
| `IndexError`        | Invalid list index                  |
| `KeyError`          | Dictionary key not found            |
| `ValueError`        | Invalid value type                  |
| `TypeError`         | Unsupported operation between types |
| `ZeroDivisionError` | Division by zero                    |
| `FileNotFoundError` | File does not exist                 |

A quick rule to remember:

* **List → IndexError**
* **Dictionary → KeyError**
* **Wrong value → ValueError**
* **Wrong type → TypeError**
* **Divide by zero → ZeroDivisionError**
