tea_varities = ['Black', 'Green', 'Oolong', 'White'];

# print(tea_varities[:2]);
tea_varities[3] = "Herbal";

# print(tea_varities[1:2]); 
# this gives only one element, therefore we can use it to access and change a single element. Example is given below

# tea_varities[1:2] = "Lemon";
# print(tea_varities);
# There is a problem as we seen i.e all individual characters of the string "Lemon" is treated as single element to store in the list. The problem is solved using below syntax.

tea_varities[1:2] = ["Lemon"];
# print(tea_varities);
# Therefore using above syntax we can also add two or more elements as shown below

tea_varities[1:3] = ["Green", "Masala"];
# print(tea_varities);

# print(tea_varities[1:1]);
# above condition will generate an empty list. Therefore this syntax is used to insert  the elemets in the list at the given index. Example is given below

tea_varities[1:1] = ["test","test1"];
# print(tea_varities);

# To delete the elements from the list we can use the below syntax
tea_varities[1:3] = [];
# print(tea_varities);

# append() method is used to add the elements at the end of the list
tea_varities.append("Oolong");
# print(tea_varities);

# insert() method is used to add the elements at the given index
tea_varities.insert(2, "White");
# print(tea_varities);

# remove() method is used to remove the elements from the list
tea_varities.remove("White");
# print(tea_varities);

# pop() method is used to remove the elements from the list at the given index
tea_varities.pop(2);
# print(tea_varities);    

# copy() method is used to copy the elements of the list to another list . Note : This is deep copy i.e. changes in the copied list will not affect the original list.
tea_varities_copy = tea_varities.copy();
tea_varities_copy.append("Lemon"); 
# print(tea_varities_copy);
# print(tea_varities);

# list comprehension is used for creating a list from a range or an iterable object by applying a specified operation on each of its items
squares = [x**2 for x in range(10)]; 
print(squares);

# list comprehension can also be used to filter the elements from the list
even_squares = [x**2 for x in range(10) if x%2 == 0];
print(even_squares);

# list comprehension can also be used to create a list of tuples,dictionaries etc.
squares_tuples = [(x, x**2) for x in range(10)];
print(squares_tuples);

