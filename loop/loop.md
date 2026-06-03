### What is a Loop in Python?

A **loop** is used to execute a block of code repeatedly until a condition is met.

Instead of writing:

```python
print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")
```

you can use a loop:

```python
for i in range(5):
    print("Hello")
```

Output:

```text
Hello
Hello
Hello
Hello
Hello
```

---

# Types of Loops in Python

## 1. `for` Loop

Used when you know how many times you want to repeat something.

```python
for i in range(5):
    print(i)
```

Output:

```text
0
1
2
3
4
```

### Loop through a list

```python
names = ["Ram", "Shyam", "Mohan"]

for name in names:
    print(name)
```

Output:

```text
Ram
Shyam
Mohan
```

---

## 2. `while` Loop

Used when you want to repeat until a condition becomes false.

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

Output:

```text
1
2
3
4
5
```

---

# Infinite Loop

```python
while True:
    print("Hello")
```

This runs forever until you stop the program.

---

# `break`

Stops the loop immediately.

```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

Output:

```text
0
1
2
3
4
```

---

# `continue`

Skips the current iteration and moves to the next one.

```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

Output:

```text
0
1
3
4
```

---

# `pass`

Does nothing; acts as a placeholder.

```python
for i in range(5):
    pass
```

---

# Nested Loop

A loop inside another loop.

```python
for i in range(3):
    for j in range(2):
        print(i, j)
```

Output:

```text
0 0
0 1
1 0
1 1
2 0
2 1
```

---

# Interview Definition

> A loop is a control structure that repeatedly executes a block of code until a specified condition is met.

### Quick Summary

| Loop       | Use Case                               |
| ---------- | -------------------------------------- |
| `for`      | When the number of iterations is known |
| `while`    | When iterations depend on a condition  |
| `break`    | Exit the loop                          |
| `continue` | Skip current iteration                 |
| `pass`     | Placeholder statement                  |

### Example Question

**Print numbers from 1 to 10:**

```python
for i in range(1, 11):
    print(i)
```

**Find the sum of 1 to 100:**

```python
total = 0

for i in range(1, 101):
    total += i

print(total)
```

Output:

```text
5050
```
