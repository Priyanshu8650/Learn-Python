#  **** Common string Methods****



#  1.  changing Method =>

text = "hello world"
print(text.upper())  # output: "HELLO WORLD"
print(text.lower()) #output: "hello world"
print(text.title()) # output: "Hello World"
print(text.capitalize()) #output: "Hello world"


#  2. Removing whitespace =>


text = " hello rohan "
print(text.strip()) # output: "hello rohan"
print(text.lstrip()) # output: "hello rohan "
print(text.rstrip()) # output: " hello rohan"



#   3. Finding and Replacing =>



text = "python is fun and fun and fun"
print(text.find("fun"))  # output: 10
print(text.replace("fun","awesome"))  #output: "python is awesome and awesome and awesome"



#  4. checking string properties =>


text = "python123"
print(text.isalpha())  # output: False
print(text.isdigit())  # output: False
print(text.isalnum())  # output: True
print(text.isspace())  # output: False



#   5. len() -Get Length of a string =>


text = "hello, python!"
print(len(text))  # output: 14


#  6. splitting and joining =>

text = "apple,banana,orange"
fruits =text.split(",")
print(fruits)
print(" - ".join(fruits))
#  you can learn split and joining in detail later. 