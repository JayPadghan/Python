chai_types = {"Masala": 10, "Ginger": 5, "Oolang": 3};
# print(len(chai_types));
# print(chai_types["Masala"]); 
# print(chai_types["Masalaa"]); # if key is not present then it will throw an error
# print(chai_types.get("Masalaa")); # if key is not present then it will return None

# To add the elements in the dictionary and if the key is already present then update the existing element's value in the dictionary we can use the below syntax
chai_types["Ginger"] = 2; # this will update the value of the key "Ginger" from 5 to 2
chai_types["Lemon"] = 100; # this will add the element in the dictionary
# print(chai_types);

# Iterating over the dictionary
# Method -1
# for chai in chai_types:
    # print(chai, chai_types[chai]);

# Method -2
# for key, value in chai_types.items():
#     print(key,value);

# Questioning the dictionary
# if "Masala" in chai_types:
#     print("Yes");
# else:
#     print("No");

# pop() method is used to remove the elements from the dictionary at the given key
# chai_types.pop("Ginger");
# print(chai_types);

# chai_types.popitem(); # this will remove the last element from the dictionary
# print(chai_types);

del chai_types["Ginger"]; # this will remove the element from the dictionary at the given key

# copying the dictionary
chai_types_copy = chai_types; # this is shallow copy i.e. changes in the copied dictionary will affect the original dictionary

chai_types_copy = chai_types.copy(); # this is deep copy i.e. changes in the copied dictionary will not affect the original dictionary

# Dictionary in dictionary
tea_shop = {
    "chai" : {
        "Masala": 10,
        "Ginger": 5,
        "Oolang": 3
    },
    "tea" : {
        "Green": 10,
        "Black": 5,
        "White": 3
    }
}
# print(tea_shop["chai"]["Masala"]);

# Dictionary comprehension
squared_nums = {x:x**2 for x in range(6)};
# print(squared_nums);
# squared_nums.clear(); # this will remove all the elements from the dictionary

keys = ["Masala", "Ginger", "Oolang"];
default_value = "Delicious";
new_chai_types = dict.fromkeys(keys, default_value);
print(new_chai_types);

