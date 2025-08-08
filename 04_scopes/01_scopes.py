x = 99

# ******************** 1 *****************
# def func():
#     x = 88
# func()
# print(x)


# ********* 2 ***********
# def f1():
#     x = 66
#     def f2():
#         print(x)
#     f2()
# f1()

# ***** 3 ********
# def f1():
#     def f2():
#         print(x)
#     f2()
# f1()



# *********** 4  - Closure *********
# closure is a function object that has access to variables in its enclosing scope even if the variables are not in the scope of the function.

# How Closures Work
# (1) Nested Function: A closure involves a nested function defined inside another function (the enclosing function).  (2) Variable Binding: The nested function captures and remembers the variables from the enclosing function's scope.   (3)Returning the Nested Function: The enclosing function returns the nested function, which can then be called later.

def f1():
    x = 66
    def f2():
        print(x)
    return f2        # this returns the whole definition of f2() and also the references of the variables which are accociated with this function
myResult = f1()
myResult()


# another closure example 
def make_multiplier(factor):
    def multiplier(x):
        return x * factor
    return multiplier

# Create a multiplier function
double = make_multiplier(2)
triple = make_multiplier(3)

# Use the multiplier functions
print(double(5))  # Output: 10
print(triple(5))  # Output: 15