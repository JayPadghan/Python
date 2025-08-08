# Problem 1: Timing Function Execution --> Write a decorator that measures the time a function takes to execute

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Calling {func.__name__} takes {end-start} time")
        return result
    return wrapper

@timer
def time_delay(n):
    time.sleep(n)

time_delay(2)


# Theory : Decorators allows you to modify the behavior of a function or method. They are often used to add functionality to existing code in a clean and readable way. They are commonly used for logging, access control, caching, and more. 

# How Decorators Work :
# 1)Function as an Argument: A decorator is a function that takes another function as an argument.
# 2)Wrapper Function: Inside the decorator, a wrapper function is defined that adds some functionality before and/or after calling the original function.
# 3)Return the Wrapper: The decorator returns the wrapper function, which replaces the original function.