# Behind the scene of loops in python
# We have two things : Itearation tool and Iterable Objects.
# Iteration tools are : for , comprehension etc which iterates on Iterable objects.
# Iterable Objects are : lists,str,tuple,file etc on which iteration is possible.
# When a Iteration tool is executed on a Iterable object then, firstly tool sends a query to the object that asks whether the object is iterable or not using method : iter()
# In response to the iter(), objects sends __next__ or next() which indicates that it is iterable.
# The loop then repeatedly calls the next() method on this iterator object to get each element from the sequence, until the sequence is exhausted and raises a StopIteration exception.




f = open(r"C:\Users\Jay Padghan\OneDrive\Desktop\Coding\Python\02_iteration_tools\practice.py")    # the whole file is now loaded in variable f.
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())


# print(f.__next__())
# print(f.__next__())
# print(f.__next__())
# print(f.__next__())
# print(f.__next__())


# Difference between readline() and __next__() : both are used to iterate over data
# readline() : generally used with file objects. Reads a single line from a file as a string. Returns an empty string("") when the end of the file is reached.
# __next__() : generally used with iterators, including file objects. Retrieves the next item in an iterator. For file objects, it returns the next line. Raises a StopIteration exception when the end of the file is reached.
# __next__() is the core internal method while readline() uses this method and handles the exception 

# Using for loop
# for line in open(r"C:\Users\Jay Padghan\OneDrive\Desktop\Coding\Python\02_iteration_tools\practice.py"):
#     print(line, end='')

# Using while loop
# while True:
#     line = f.readline()
#     if not line : break
#     print(line, end="") 


# iter() method is used to obtain an iterator from an iterable object.
# An iterator is an object that enables us to traverse through a collection of items one element at a time.
# iterator object has a method : __next__() or next()
myList = [1,2,3,4]
I = iter(myList);

print(I); # gives the memory address of the first element of the iterable object. Also Iterator maintains a pointer that indiactes the current position in iterable object.

# print(I.__next__());
# print(I.__next__());
# print(I.__next__());
# print(next(I));
# print(I.__next__());



# In case of file which is loaded in variable f as given below, the iter() : process of generating Iterator from Iterable object has already done in file,when we do load up process i.e. when we do open().
# print(iter(f) is f);
# print(iter(f) is f.__iter__());

# But above case is not posssible for Iterable objects.
# print(iter(myList) is myList)


# Dictionary are also iterable

# Using direct for loop :
D = {'a':1, 'b':2}
# for keys in D.keys():
#     print(keys)


# Iterating dict manually
i = iter(D)
# print(next(i));
# print(next(i));
# print(next(i));




# lets check whether range() is iterable or not
x = iter(range(4))
print(x.__next__())
print(x.__next__())
print(x.__next__())
print(x.__next__())
print(x.__next__())