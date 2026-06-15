You can use these interview notes:

# AsyncIO, Event Loop, Blocking and Non-Blocking in Python

## 1. What is AsyncIO?

`asyncio` is a Python library used for asynchronous programming. It allows multiple tasks to run concurrently without creating multiple threads.

It is mainly used for:

* API calls
* Database operations
* File I/O
* Web scraping
* Network applications

Example:

```python
import asyncio

async def greet():
    print("Hello")
    await asyncio.sleep(2)
    print("World")

asyncio.run(greet())
```

---

## 2. What is an Event Loop?

The Event Loop is the core of `asyncio`.

Its job is to:

1. Start asynchronous tasks.
2. Monitor tasks.
3. Pause tasks that are waiting.
4. Run other available tasks.
5. Resume paused tasks when they are ready.

Think of it as a manager that keeps switching between tasks efficiently.

Example:

```python
import asyncio

async def task():
    await asyncio.sleep(1)
    print("Task Completed")

asyncio.run(task())
```

Here, the Event Loop manages the execution of `task()`.

---

## 3. What is a Blocking Program?

A blocking program waits for one task to finish before starting the next task.

Example:

```python
import time

print("Task 1")
time.sleep(3)   # Blocks execution
print("Task 2")
```

Output:

```text
Task 1
(wait 3 seconds)
Task 2
```

Problems:

* Wastes CPU time.
* Slower performance.
* Other tasks cannot run while waiting.

---

## 4. What is a Non-Blocking Program?

A non-blocking program allows other tasks to run while one task is waiting.

Example:

```python
import asyncio

async def task():
    print("Start")
    await asyncio.sleep(3)
    print("End")

asyncio.run(task())
```

Here, `await` does not block the entire program. The Event Loop can execute other tasks during the waiting period.

Benefits:

* Better performance.
* Efficient resource usage.
* Suitable for I/O operations.

---

## 5. Blocking vs Non-Blocking

| Blocking                  | Non-Blocking                    |
| ------------------------- | ------------------------------- |
| Waits for task completion | Continues executing other tasks |
| Slower for I/O operations | Faster for I/O operations       |
| Uses `time.sleep()`       | Uses `await asyncio.sleep()`    |
| Sequential execution      | Concurrent execution            |
| Less efficient            | More efficient                  |

---

## 6. Interview Definition

**AsyncIO:**
"AsyncIO is Python's built-in library for asynchronous programming. It uses an Event Loop along with `async` and `await` keywords to execute multiple I/O-bound tasks concurrently without blocking the main thread."

**Event Loop:**
"The Event Loop is the central component of AsyncIO that schedules, manages, pauses, and resumes asynchronous tasks."

**Blocking Program:**
"A blocking program waits for an operation to complete before moving to the next instruction."

**Non-Blocking Program:**
"A non-blocking program allows other tasks to execute while waiting for an operation to complete, improving overall performance."

### Simple Real-Life Example

* **Blocking:** Standing in a queue and waiting until your order is ready.
* **Non-Blocking:** Ordering food, getting a token, and doing other work until your order is called.

This is exactly how AsyncIO and the Event Loop work in Python.
