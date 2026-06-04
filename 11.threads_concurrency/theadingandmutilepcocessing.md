# Python Threading vs Multiprocessing Notes

## What is Concurrency?

Concurrency means handling multiple tasks at the same time.

Example:

* Downloading files
* Processing requests
* Handling multiple users
* Running background jobs

Python provides two main ways:

1. **Threading**
2. **Multiprocessing**

---

# Threading

## What is a Thread?

A thread is the smallest unit of execution inside a process.

Multiple threads share:

* Same memory
* Same variables
* Same resources

### Example

```text
Process
├── Thread 1
├── Thread 2
├── Thread 3
└── Thread 4
```

---

## When to Use Threading?

Best for **I/O-bound tasks**:

* API calls
* Database queries
* File reading/writing
* Network requests
* Chat applications

---

## Threading Example

```python
import threading
import time

def task():
    for i in range(5):
        print("Running...")
        time.sleep(1)

t1 = threading.Thread(target=task)

t1.start()

t1.join()

print("Completed")
```

---

## Multiple Threads

```python
import threading
import time

def worker(name):
    for i in range(3):
        print(name)
        time.sleep(1)

t1 = threading.Thread(target=worker, args=("Thread-1",))
t2 = threading.Thread(target=worker, args=("Thread-2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Done")
```

---

# Multiprocessing

## What is a Process?

A process is an independent program execution unit.

Each process has:

* Separate memory
* Separate resources
* Separate Python interpreter

### Example

```text
Operating System
├── Process 1
├── Process 2
├── Process 3
└── Process 4
```

---

## When to Use Multiprocessing?

Best for **CPU-bound tasks**:

* Image processing
* Video processing
* AI/ML computations
* Data analysis
* Mathematical calculations

---

## Multiprocessing Example

```python
from multiprocessing import Process
import time

def task():
    for i in range(5):
        print("Running...")
        time.sleep(1)

p1 = Process(target=task)

p1.start()

p1.join()

print("Completed")
```

---

## Multiple Processes

```python
from multiprocessing import Process

def worker(name):
    print(name)

p1 = Process(target=worker, args=("Process-1",))
p2 = Process(target=worker, args=("Process-2",))

p1.start()
p2.start()

p1.join()
p2.join()
```

---

# GIL (Global Interpreter Lock)

One of the most important Python interview topics.

## What is GIL?

The **Global Interpreter Lock (GIL)** is a mechanism in CPython that allows only one thread to execute Python bytecode at a time.

### Effect

Even if you create:

```python
10 threads
```

Only one thread executes Python code at a given moment.

---

## Why GIL Exists?

To protect shared memory and simplify memory management.

---

## Impact of GIL

### CPU-bound Tasks

Threading is NOT efficient.

Example:

```python
Large calculations
Image processing
AI computations
```

Use:

```python
Multiprocessing
```

---

### I/O-bound Tasks

Threading works well because threads spend most of their time waiting.

Example:

```python
Database calls
API requests
File downloads
```

Use:

```python
Threading
```

---

# Threading vs Multiprocessing

| Feature       | Threading   | Multiprocessing |
| ------------- | ----------- | --------------- |
| Unit          | Thread      | Process         |
| Memory        | Shared      | Separate        |
| Speed         | Lightweight | Heavyweight     |
| GIL Affected  | Yes         | No              |
| CPU Tasks     | Poor        | Excellent       |
| I/O Tasks     | Excellent   | Good            |
| Startup Cost  | Low         | High            |
| Communication | Easy        | More Complex    |

---

# Real-Life Example

## Threading

Restaurant Waiters

```text
Restaurant
├── Waiter 1
├── Waiter 2
├── Waiter 3
```

All waiters share:

* Same kitchen
* Same menu
* Same restaurant

This is like threads sharing memory.

---

## Multiprocessing

Separate Restaurants

```text
Restaurant A
Restaurant B
Restaurant C
```

Each restaurant has:

* Own kitchen
* Own staff
* Own inventory

This is like processes having separate memory.

---

# Thread Pool

Instead of creating threads repeatedly:

```python
from concurrent.futures import ThreadPoolExecutor

def square(n):
    return n * n

with ThreadPoolExecutor(max_workers=5) as executor:
    results = executor.map(square, [1,2,3,4,5])

print(list(results))
```

Output:

```python
[1, 4, 9, 16, 25]
```

---

# Process Pool

```python
from concurrent.futures import ProcessPoolExecutor

def square(n):
    return n * n

with ProcessPoolExecutor() as executor:
    results = executor.map(square, [1,2,3,4,5])

print(list(results))
```

Output:

```python
[1, 4, 9, 16, 25]
```

---

# Real-World Architecture Example

### AI Voice Calling Platform

If you're building an AI calling platform handling thousands of calls:

### Use Threading For

* WebSocket connections
* Audio streaming
* API requests
* Database operations

### Use Multiprocessing For

* Speech-to-Text models
* AI inference
* Text-to-Speech generation
* Audio processing

### Production Setup

```text
Load Balancer
      │
      ▼
API Servers (Threading)
      │
      ▼
Message Queue (Kafka/RabbitMQ)
      │
      ▼
AI Workers (Multiprocessing)
      │
      ▼
Redis Cache
      │
      ▼
Database
```

This architecture can scale to tens of thousands of concurrent users.

---

# Interview Questions

## What is the difference between Thread and Process?

* Thread shares memory with other threads.
* Process has its own memory space.

---

## What is GIL?

GIL (Global Interpreter Lock) allows only one thread to execute Python bytecode at a time in CPython.

---

## When should you use Threading?

For I/O-bound tasks:

* API calls
* File operations
* Network requests

---

## When should you use Multiprocessing?

For CPU-bound tasks:

* Data processing
* AI/ML workloads
* Image/video processing

---

## Why is Multiprocessing faster for CPU-intensive work?

Because each process has its own Python interpreter and is not restricted by the GIL.

---

# Quick Revision

```python
# Threading
import threading

thread = threading.Thread(
    target=function
)

thread.start()
thread.join()

# Multiprocessing
from multiprocessing import Process

process = Process(
    target=function
)

process.start()
process.join()
```

### One-Line Definition

**Threading** is used for concurrent I/O-bound tasks by sharing memory within a process, while **Multiprocessing** uses multiple independent processes to achieve true parallelism for CPU-bound tasks.
