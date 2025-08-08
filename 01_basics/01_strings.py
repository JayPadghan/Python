# Slicing --> -ve numbers also possible which results in taking values from backward sides
num = '0123456789';
slice_num = num[:];
# slice_num = num[3:];
# slice_num = num[:7];
# slice_num = num[1:7:2];
# print(slice_num);


# Methods

chai = 'Masala chai';
# print(len(chai));
# print(chai.lower());
# print(chai.upper());
# print(chai);  # indicates it is immutable

tea = '     Ginger tea     ';
# print(tea);
# print(tea.strip());

tea1 = "Lemon chai";
# print("Lemon" in tea1);
# print("Lemonaa" in tea1);
# print(tea1.replace("Lemon", "Mint")); 
# print(tea1.find("chai"));  # we can give a single character also. If in case give thing is not found then it returns -1.



# Converting String to List
chai_1 = "Lemon, Ginger, Masala, Mint";
# print(chai_1.split(", "));  


chai_2 = "Masala chai chai chai";
# print(chai_2.count("chai"));

chai_3 = "Mint";
quantity = 2;
order = "I ordered {} cups of {} chai";
# print(order.format(quantity,chai_3));



# converting List to String
chai_variety = ["Lemon", "Mint", "Masala"];
# print("".join(chai_variety));
# print("-".join(chai_variety));
# print(" ".join(chai_variety));
# print(", ".join(chai_variety));



# forward slash(\) is used along with double qoutes("") to tell python that double qoute should include in string
chai_4 = "He said, \"Masala chai is awesome\" ";
# print(chai_4);

# Forward slash present in the window's file path creates lots of problem.
# path = "c:\user\pwd";
# print(path);
# To solve above problem we use :
path_1 = "c:\\user\\pwd";
print(path_1);
# OR
path_2 = r"c:\user\pwd";  # after r the string is consider as raw string
print(path_2);
