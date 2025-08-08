# Objects Types/ Data types

- Number : 1234, 3.1415, 3+4j, 0b111, Decimal(), Fraction()

- String : 'bus' , "car's", b'a\x01c' , u'sp\xc4m'

- List : [1, [2, 'three'], 4.5], list(range(10))

- Tuple : (1, 'spam', 4, 'U'), tuple('spam'), namedtuple

- Dictionary : {'food' : 'spam', 'taste' : 'yum'}, dict(hours=10)

- Set : set('abc'), {'a', 'b', 'c'}

- File : open('eggs.txt'), open(r'C:\ham.bin', 'wb')

- Boolean : True, false
- None : None
- Functions, modules, classes

- Advance : Decorators, Generators, Iterators, MetaProgramming


<!-- Jab hum (x = 5) likte hai toh x variable ka koi datatype nahi hota kyuki konsa datatype hoga yeh information sirf value ke pass store hoti hai i.e. in the memory  therefore --> variable ka koi bhi datatype nahi hota , variable me jo value store ho rahi hai uska datatype hota hai-->

<!-- Immediate garbage collection nahi hota hai, thoda time lagta hai -->

.
.
.
.

# NUMBERS
- Iss datatype me integer,decimal,fraction,complex numbers include hai. It also treat Boolean as Numbers internally. Also somewhat Sets are also treat as Numbers internally.
- Python has large field for Numbers. It handles Numbers with more precision and accuracy.It is capable of doing large calculations easily.
- When we do mathematical operations then try to keep all Operands of same datatypes i.e.  (int + int) * int   
- int(40.00) --> 40
- float(23) --> 23.00
- 'sun'+'flower' --> sunflower

- repr() is used for generating unambiguous string representation of objects. Used for debugging and development purposes to get the complete information of an object.
- str() is used to create human readable string representation of objects.
- print() is used to display text, and it internally calls str() to convert objects into printable strings before printing them.

- 2 < 3 < 4 means (2 < 3) and (3 < 4) --> returns True
- 1 == 2 < 3 means (1 == 2) and (2 < 3) --> returns False
- we have library called (math) --> import math consists of methods like floor(),trunc() etc.
- we can also use external libraries by import them.
- we can easily handle number system like binary, hexadecimal, octal. For octal conversion we have --> (oct(64) gives '0o100')
For hexa we have --> (hex(64) gives '0x40') and for binary we have --> (bin(64) gives '0b1000000').


- we have library called random.
Consists of methods like : random.random() generate values between 0 and 1.
Next method we have : random.randint(1,10) generates integer values between given range.

- Suppose let we have list as : x1 = ['car','bus','cycle','plane']
method : random.choice(x1) gives a random value from the list.
method : random.shuffle(x1) gives a list with values at random positions

- (0.1 + 0.1 + 0.1) - 0.3 gives 5.5511151233832e-17 i.e. donot gives the desired value (0.0) . To get the desired value we need to import a library : 
from decimal import Decimal . After this we can do : 
Decimal('0.1') + Decimal('0.1') + Decimal('0.1') - Decimal('0.3')

- setone = {1,2,3,4}
For union : setone | {1,3}
For intersection : setone & {1,3}
Note : If we subtract whole set i.e  : setone - {1,2,3,4} this gives answer as : set() instead of {} because {} represents an empty dictionary.
.
.
.
.
.
# Strings
- slicing of string :
num = '0123456789'
--> slice_num = num[start_idx : last_idx] where last_idx is not included.
--> Also we can do num[start_idx : last_idx : skip_idx] where skip_idx skips the (skip_idx-1) characters.



# Note 
m = [1,2,3]
m = n;
m == n ;   --> returns true
m is n   --> returnsn true


m = [1,2,3];
n = [1,2,3];
m == n    --> returns true
m is n    --> returns false