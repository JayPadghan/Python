

# *********** 1- reverse string ***********

# str = "Python";
# rev_str = "";

# for char in str:
#     rev_str = char + rev_str;

# print(rev_str);




# *********** 2 - first non-repeating character **********
str1 = "peeper";

# for char in str1:
#     if str1.count(char) == 1:
#         print(char)
#         break;



# ********** 3 **************
# while True:
#     number = int(input("Enter value between 1 nad 10 : "))
#     if 1 <= number <= 10 :
#         print("Thanks")
#         break
#     else:
#         print("Invalid number, try again")




# ********** 4 : prime number checker*********
# number = 17
# isPrime = True;

# if number > 1:
#     for i in range(2,number):
#         if (number % i) == 0:
#             isPrime = False
#             break;
# print(isPrime);






# ********** 5 : dulpicate element in LIst ****************

items = ["apple", "banana", "orange", "apple", "mango"]

unique_items = set();

# for item in items:
#     if item in unique_items:
#         print("Duplicate : ",item)
#         break
#     unique_items.add(item);








# *********** 6 *********************
# Implement an exponential backoff strategy that doubles the wait time between retries, starting from 1 second, but stops after 5 retries.
import time

wait_time = 1;
max_retries = 5;
attempts = 0;

while attempts < max_retries:
    print("Attempts", attempts+1, "- wait_time", wait_time)
    time.sleep(wait_time)
    wait_time *= 2
    attempts += 1