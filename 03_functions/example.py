# Use default value in function
# name is called the parameter not argument
# def greet(name = "User"):
#     return "Hello, " + name + " !"

# print(greet())
# print(greet("xyz"))





# lambda function : it is an unnamed function defined using the lambda keyword. It can have multiple parameters but only one expression, which is evaluated and returned.
# It is used when our function is used only single time.
 
# add = lambda x,y: x+y
# print(add(3,4))



# *args : It is used in function definitions to allow the function to accept a multiple number of parameters.
# This makes it possible to pass a flexible number of parameters to a function, which are then recieved as a tuple.

# def sum_all(*args):
#     print(args)   # this will show that args is a tuple
#     for i in args:    # since it is tuple we can do iteration on it
#         print(i*2)
#     return sum(args)

# print(sum_all(1,2,3))
# print(sum_all(1,2,3,4,5))






# **kwargs : It is used in function definitions to allow the function to accept a flexible number of keyword arguments.
# This makes it possible to pass a flexible number of keyword arguments to a function, which are then recieved as a dictionary.
# def print_kwargs(**kwargs):
#     # print(kwargs)    # this shows that kwargs is a dictionary

#     for key,value in kwargs.items():
#         print(f"{key}: {value}")

# print_kwargs(name = "One", power = 1)
# print_kwargs(name = "Two")
# print_kwargs(name = "One", power = 1, value="positive")




# A generator function is a special type of function that returns an iterator object which can be iterated one value at a time. Instead of using return, a generator function uses the yield keyword to return values one at a time, pausing the function's state between each yield.
# Generators offer several benefits over lists, tuples, and sets. One of the main benefits of generators is that they allow you to generate the values on the fly, rather than having to create and store the entire sequence in memory. This makes generators a powerful tool for working with large or complex.

def countdown(n):
    while n > 0:
        yield n
        n -= 1

# Create a generator object
cd = countdown(5)

# Iterate over the generator object
# for number in cd:
#     print(number)


# iterating manually over the generator object
print(next(cd))
print(next(cd))
print(next(cd))
print(next(cd))
print(next(cd))
print(next(cd))  # this will give error as the generator object has no more values to yield


# cd donot stores the whole sequence in memory, it stores the information of how to generate the sequence.
# cd --> stores the generator object, which is an iterator that can be iterated over using a for loop. When the for loop is executed, the generator function countdown() is called, and the function's state is paused at the yield statement. The value of n is returned by the yield statement, and the function's state is paused until the next iteration of the for loop. This process continues until the generator function has no more values to yield, at which point the for loop completes.