#  Write a function to calculate and return the square of a number.

# def square(number):
#     return number**2

# print(square(5))

# Create a function that takes two numbers as parameters and returns their sum.

# def sum(x,y):
#     return x+y

# print(sum(7,8))


# Write a function multiply that multiplies two numbers, but can also accept and multiply strings.

# def multiply(x,y):
#     return x*y

# print(multiply(7,7))
# print(multiply('e',2))

# Create a function that returns both the area and circumference of a circle given its radius.

# def circle(redius):
#     area = 3.14*redius**2
#     c = 3.14*redius*2
#     return area,c

# a,b = circle(8)

# print(f"area of circle:{a} and circumference:{b}")

# Write a function that greets a user. If no name is provided, it should greet with a default name.

# def greet(user="user"):
#     return f"hi {user} !"

# print(greet("ram"))
# print(greet())
    
#  Create a lambda function to compute the cube of a number.

# cube= lambda x:x**3

# print(cube(5))

#  Function with *args
#  Problem: Write a function that takes variable number of arguments and returns their sum.

# def fun(*arg):
#     return sum(arg)
# print(fun(1,2,3,4,5,6))

# def fun(*arg):
#     for i in arg:
#         print(i*arg)

# fun(1,2,3,4,5,6)

# 8. Function with **kwargs
# Problem: Create a function that accepts any number of keyword arguments and prints them in the format key: value.

# def fun(**args):
#     for key,value in args.items():
#         print(f"{key}:{value}")

# fun(name="ram",age=23, cl="1st")

# Generator Function with yield
# Problem: Write a generator function that yields even numbers up to a specified limit.

