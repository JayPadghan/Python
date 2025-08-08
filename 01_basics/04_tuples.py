# Tuples : ordered, immutable, allows duplicate elements. Similar to lists but immutable.
tea_types = ("Green","Black","Oolong","White","Herbal");

# We can do slicing, accessing through index etc. similar to lists.

more_tea = ("Earl Grey","Assam","Darjeeling","Assam");
all_tea = more_tea + tea_types;
# print(all_tea);

# count() functions are available for tuples as well.
# print(more_tea.count("Assam"));

# we can store tuple's element in number of variables . Note : No.of variables required = No. of elements in the tuple
chai_types = ("Black","Green","Oolang");
(black,green,Oolang) = chai_types;
print(black);