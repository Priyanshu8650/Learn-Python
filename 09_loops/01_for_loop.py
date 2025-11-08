#       ****For Loops in Python****
#
#          What are For Loops?
#            
#            .For loops are used to iterate over a sequence (e.g., list, string, range).
#            .They execute a block of code repeatedly for each item in the sequence.
#
#         Syntax:
#         
#               for item in sequence:
#                    # Code to execute for each item

#         Example:
# 
fruits = ["apple", "banana", "cherry"]
 
for fruit in fruits:
   print(fruit)

#         Using range():
#               
#                   .The range() function generates a sequence of numbers.
#
#         Example:
# 
for i in range(5):
    print(i)  # Output: 0, 1, 2, 3, 4


print('OTHER EXAMPLES')



for i in range(2,8):  #range function goes to 2 to (8-1) i.e. 7 in this case.
    print(i)

# print table 

print('Table of five') 


for i in range(1,11):
    print('5 x' ,i, '=' ,i*5)


