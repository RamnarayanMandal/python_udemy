I've reorganized your notes into a cleaner, interview-friendly notebook format.

# Python OOP (Object-Oriented Programming) Notes

## What is OOP?

Object-Oriented Programming (OOP) is a programming paradigm that organizes code into objects. An object contains both data (attributes) and behavior (methods).

### Benefits of OOP

* Code Reusability
* Modularity
* Scalability
* Easy Maintenance
* Better Security through Encapsulation

---

# 1. Class

A class is a blueprint for creating objects.

### Example

```python
class Dog:
    pass
```

---

# 2. Object

An object is an instance of a class.

### Example

```python
class Dog:
    def __init__(self, name):
        self.name = name

my_dog = Dog("Buddy")

print(my_dog.name)
```

Output:

```python
Buddy
```

---

# 3. Constructor

A constructor is a special method that is automatically called when an object is created.

In Python, constructors are defined using `__init__()`.

### Example

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = Person("Alice", 25)

print(person1.name)
print(person1.age)
```

Output:

```python
Alice
25
```

---

# 4. Encapsulation

Encapsulation means wrapping data and methods together into a single unit and restricting direct access to data.

### Example

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
```

Output:

```python
1500
```

### Private Variable

```python
self.__balance
```

Double underscore (`__`) makes it private.

---

# 5. Inheritance

Inheritance allows a child class to acquire properties and methods from a parent class.

### Example

```python
class Animal:

    def speak(self):
        return "Animal speaks"

class Dog(Animal):

    def eat(self):
        return "Dog eats"

dog = Dog()

print(dog.speak())
print(dog.eat())
```

Output:

```python
Animal speaks
Dog eats
```

### Types of Inheritance

1. Single Inheritance
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance

---

# 6. Polymorphism

Polymorphism means "many forms".

Different classes can use the same method name but provide different implementations.

### Example

```python
class Dog:
    def sound(self):
        return "Bark"

class Cat:
    def sound(self):
        return "Meow"

animals = [Dog(), Cat()]

for animal in animals:
    print(animal.sound())
```

Output:

```python
Bark
Meow
```

---

# 7. Abstraction

Abstraction hides implementation details and only shows essential features.

### Example

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        return "Car Started"

car = Car()

print(car.start())
```

Output:

```python
Car Started
```

---

# 8. super() Function

Used to call methods or constructors of the parent class.

### Example

```python
class Animal:

    def __init__(self):
        print("Animal Constructor")

class Dog(Animal):

    def __init__(self):
        super().__init__()
        print("Dog Constructor")

dog = Dog()
```

Output:

```python
Animal Constructor
Dog Constructor
```

---

# Explicit Parent Class Call

```python
class Animal:

    def speak(self):
        return "Animal speaks"

class Dog(Animal):

    def speak(self):
        return Animal.speak(self) + " and Dog barks"

dog = Dog()

print(dog.speak())
```

Output:

```python
Animal speaks and Dog barks
```

---

# 9. Method Resolution Order (MRO)

MRO determines the order in which Python searches for methods in multiple inheritance.

### Example

```python
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print(D.mro())
```

Output:

```python
[<class '__main__.D'>,
 <class '__main__.B'>,
 <class '__main__.C'>,
 <class '__main__.A'>,
 <class 'object'>]
```

---

# 10. Static Method

A static method belongs to the class and does not require `self` or `cls`.

### Example

```python
class MathUtils:

    @staticmethod
    def add(a, b):
        return a + b

print(MathUtils.add(5, 3))
```

Output:

```python
8
```

### Use Cases

* Utility Functions
* Validation Functions
* Helper Methods

---

# 11. Class Method

A class method works with class-level variables.

Uses `cls` parameter.

### Example

```python
class Person:

    population = 0

    def __init__(self, name):
        self.name = name
        Person.population += 1

    @classmethod
    def get_population(cls):
        return cls.population

p1 = Person("Alice")
p2 = Person("Bob")

print(Person.get_population())
```

Output:

```python
2
```

---

# Difference Between Static Method and Class Method

| Static Method                          | Class Method               |
| -------------------------------------- | -------------------------- |
| Uses no special parameter              | Uses cls                   |
| Cannot access class variables directly | Can access class variables |
| Utility methods                        | Factory methods            |
| @staticmethod                          | @classmethod               |

---

# 12. Getter and Setter

Getter retrieves data.

Setter updates data with validation.

### Example

```python
class Person:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):

        if value.strip():
            self._name = value
        else:
            raise ValueError("Name cannot be empty")

person = Person("Alice")

print(person.name)

person.name = "Bob"

print(person.name)
```

Output:

```python
Alice
Bob
```

---

# OOP Pillars (Interview Question)

The four pillars of OOP are:

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction

### One-Line Definitions

* Encapsulation → Data hiding.
* Inheritance → Code reusability.
* Polymorphism → One interface, many forms.
* Abstraction → Hiding implementation details.

---

# Interview Definition of OOP

Object-Oriented Programming (OOP) is a programming paradigm that organizes software design around objects, which contain both data (attributes) and methods (functions). OOP improves code reusability, maintainability, and scalability through concepts such as Encapsulation, Inheritance, Polymorphism, and Abstraction.

This version is structured the way interviewers and trainers usually expect OOP notes: **Class → Object → Constructor → Encapsulation → Inheritance → Polymorphism → Abstraction → super() → MRO → Static Method → Class Method → Getter/Setter → OOP Pillars**.
