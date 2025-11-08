#     ****String Slicing****
# 
#        .Slicing allows you to extract a portion of a string using the syntax string[start:stop:step].

#   Example = 1

# text = "Hello, Python!"

# print(text[0:5])   # Output: Hello
# print(text[:5])    # Output: Hello (same as text[0:5])
# print(text[7:])    # Output: Python! (from index 7 to end)
# print(text[::2])   # Output: Hlo Pto!
# print(text[-6:-1]) # Output: ython (negative indexing)


#  Example = 2

name = "Herry"

print(name[0:2])  # goes from 0 to (2-1) thet is 0 to 1
print(name[2:-1]) #same as(2:4)


#    Example = 3

name = "Herry0123456789"

print(name[0:10:1])  #skip n-1 characters (skip 0 characters)
print(name[0:10:2])  #skip 2-1 characters (skip 1 character)
print(name[::3])  #(skip 2 characters)


print(name[:4]) #it can rum from 0 to (4-1) ie 0 to 3
print(name[1:]) #it can run from 1 to end