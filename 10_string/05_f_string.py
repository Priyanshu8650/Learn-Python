#                   *****String Formatting and f-Strings*****
# 
# 
#     Introduction =>
#                    String formatting is a powerful feature in Python that allows you to insert variables and expressions into strings in a structured way. Python provides multiple ways to format strings, including the older .format() method and the modern f-strings.

#
# 
#    (1)          ###### Using .format() Method ######
# 
#   
# 
#  :-The .format() method allows inserting values into placeholders {}:

name = "rohan"
age = 20
print("my name is {}.I am {} years old.".format(name,age))

# You can also specify positional and keyword arguments:

print("{1} is learning {0}".format("Python", "Alice"))  # Output: Alice is learning Python
print("{name} is {age} years old".format(name="Bob", age=25))


#  
# (2)      ######f-Strings (Formatted String Literals)######
# 
#     
#      :-Introduced in Python 3.6, f-strings are the most concise and readable way to format strings:

name = "aman"
aga = 25
Class = 5
print(f"hey my name is {name}. I am {age} years old. and I study in class {Class}th.")
# 
# 
# 
# (i)        *Using Expressions in f-Strings*
#            
#          :- You can perform calculations directly inside f-strings:

a = 5 
b = 4
print(f"the sum of {a} and {b} is {a+b}")
print(f"the difference of {a} and {b} is {a-b}")

#  (ii)        *Formatting Numbers*


pi = 3.14159265
print(f"Pi rounded to 2 decimal places: {pi:.2f}")

#  (iii)        *Padding and Alignment*


text = "Python"
print(f"{text:>10}")  # Right align
print(f"{text:<10}")  # Left align
print(f"{text:^10}")  # Center align