# Python Math Functions Notes

## What are Math Functions?

Math functions are built-in functions and methods provided by Python to perform mathematical calculations such as:

* Addition
* Subtraction
* Multiplication
* Division
* Powers
* Square roots
* Rounding
* Trigonometry
* Logarithms

Python provides:

1. Built-in Math Functions
2. The `math` Module

---

# 1. Built-in Math Functions

These functions can be used directly without importing any module.

---

## abs()

Returns the absolute (positive) value.

```python
print(abs(-10))
print(abs(10))
```

Output:

```python
10
10
```

---

## pow()

Returns the power of a number.

```python
print(pow(2, 3))
```

Output:

```python
8
```

Equivalent to:

```python
print(2 ** 3)
```

---

## round()

Rounds a number to the nearest value.

```python
print(round(4.6))
print(round(4.4))
```

Output:

```python
5
4
```

Round to decimal places:

```python
print(round(3.14159, 2))
```

Output:

```python
3.14
```

---

## min()

Returns the smallest value.

```python
print(min(10, 20, 30, 5))
```

Output:

```python
5
```

---

## max()

Returns the largest value.

```python
print(max(10, 20, 30, 5))
```

Output:

```python
30
```

---

## sum()

Returns the sum of all elements.

```python
numbers = [10, 20, 30]

print(sum(numbers))
```

Output:

```python
60
```

---

# 2. Math Module

To use advanced mathematical functions:

```python
import math
```

---

## math.sqrt()

Returns square root.

```python
import math

print(math.sqrt(25))
```

Output:

```python
5.0
```

---

## math.ceil()

Rounds a number upward.

```python
import math

print(math.ceil(4.1))
print(math.ceil(4.9))
```

Output:

```python
5
5
```

---

## math.floor()

Rounds a number downward.

```python
import math

print(math.floor(4.9))
```

Output:

```python
4
```

---

## math.factorial()

Returns factorial of a number.

Formula:

n! = n \times (n-1) \times (n-2) \times \cdots \times 1

Example:

```python
import math

print(math.factorial(5))
```

Output:

```python
120
```

---

## math.gcd()

Returns Greatest Common Divisor (GCD).

```python
import math

print(math.gcd(12, 18))
```

Output:

```python
6
```

---

## math.lcm()

Returns Least Common Multiple.

```python
import math

print(math.lcm(12, 18))
```

Output:

```python
36
```

---

## math.pi

Value of π (Pi).

```python
import math

print(math.pi)
```

Output:

```python
3.141592653589793
```

---

## math.e

Euler's Number.

```python
import math

print(math.e)
```

Output:

```python
2.718281828459045
```

---

# Trigonometric Functions

---

## math.sin()

```python
import math

print(math.sin(math.radians(90)))
```

Output:

```python
1.0
```

---

## math.cos()

```python
import math

print(math.cos(math.radians(0)))
```

Output:

```python
1.0
```

---

## math.tan()

```python
import math

print(math.tan(math.radians(45)))
```

Output:

```python
0.9999999999999999
```

Approximate value:

```python
1.0
```

---

# Logarithmic Functions

---

## math.log()

Natural logarithm (base e).

```python
import math

print(math.log(10))
```

Output:

```python
2.302585092994046
```

---

## math.log10()

Base-10 logarithm.

```python
import math

print(math.log10(100))
```

Output:

```python
2.0
```

---

# Exponential Functions

---

## math.exp()

Returns e raised to a power.

```python
import math

print(math.exp(2))
```

Output:

```python
7.38905609893065
```

---

# Useful Number Functions

---

## divmod()

Returns quotient and remainder.

```python
print(divmod(10, 3))
```

Output:

```python
(3, 1)
```

Meaning:

```python
10 // 3 = 3
10 % 3 = 1
```

---

# Random Number Functions

```python
import random
```

---

## random.randint()

Returns a random integer.

```python
import random

print(random.randint(1, 10))
```

Possible Output:

```python
7
```

---

## random.random()

Returns a random float between 0 and 1.

```python
import random

print(random.random())
```

Possible Output:

```python
0.7354
```

---

## random.choice()

Selects a random element.

```python
import random

names = ["Ram", "Shyam", "Mohan"]

print(random.choice(names))
```

Possible Output:

```python
Ram
```

---

# Interview Questions

## Difference Between ceil() and floor()

| ceil()        | floor()         |
| ------------- | --------------- |
| Rounds upward | Rounds downward |
| 4.1 → 5       | 4.9 → 4         |

---

## Difference Between pow() and sqrt()

| Function  | Purpose          |
| --------- | ---------------- |
| pow(x, y) | x raised to y    |
| sqrt(x)   | Square root of x |

---

## How to Find Factorial?

```python
import math

print(math.factorial(5))
```

Output:

```python
120
```

---

# Quick Revision

```python
abs(-10)

pow(2, 3)

round(3.14, 2)

min(1, 2, 3)

max(1, 2, 3)

sum([1, 2, 3])

math.sqrt(25)

math.ceil(4.1)

math.floor(4.9)

math.factorial(5)

math.gcd(12, 18)

math.lcm(12, 18)

math.pi

math.e

math.sin()

math.cos()

math.tan()

math.log()

math.exp()

divmod(10, 3)
```

### One-Line Definition

Python math functions are built-in functions and module functions used to perform arithmetic, algebraic, trigonometric, logarithmic, and statistical calculations efficiently.
