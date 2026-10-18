#  Exception Handling in Python

#  There are two stages where error may happen in a program:

#    1.During compilation - Syntax errors
#    2.During execution - Exceptions


# Syntax Error  


# 1. Something in the program is not written according to the program grammar.

# 2. Error is raised by the interpreter/compiler

# 3. You can solve it by rectifying the program


# Example : 

# print "My name is "name


# Here is some common error that you may encounter in your program:

# 1.IndexError : The IndexError is thrown when trying to access an item at an invalid index.

# str1='Brownie'
# print(str1[25]) 
# IndexError: string index out of range


# 2.ModuleNotFoundError : The ModuleNotFoundError is thrown when a module could not be found.

# import randomss
# print(randomss.randint(1, 10))
# ModuleNotFoundError: No module named 'randomss'


# 3. KeyError:  The KeyError is thrown when a key is not found in a dictionary.

# d={"name": "John", "age": 30}
# print(d["height"])  # KeyError: 'height'


# 4. TypeError : The TypeError is thrown when an operation or function is applied to an object of an inappropriate type.
# print(1 + 'a')


# 5. ValueError :The ValueError is thrown when a function's argument is of an inappropriate type.
# int("abc")


# 6. NameError :The NameError is thrown when an object could not be found.

# print(x)


# 7. # AttributeError : The AttributeError is thrown when an attribute is not found in an object.
# L = [1,2,3]
# L.upper()




# Exceptions

# 1. If things go wrong during the execution of the program(runtime). It generally happens when something unforeseen has happened.
# 2. Exceptions are raised by python runtime, You have to takle is on the fly


# Examples

# 1. Memory overflow
# 2. Divide by 0 -> logical error
# 3. Database error

# Why we should handle exceptions?
# 1. To prevent the user from seeing the ugly traceback.
# 2.To prevent our code to seen and hacked by the user.

# How to handle exceptions in Python?
# 1. Using try and except blocks

#  let's create file

# with open('file.txt','w') as f:
#     f.write("Is everything ok?")


# # Try catch demo
# try:
#     with open('filessss.txt','r') as f:
#      print(f.read())
# except:
#    print("File not found")     
    
# Catching specific exception

try:
    with open('filesssss.txt','r') as f:
     print(f.read())

     print(x)
except FileNotFoundError:
   print("File not found")
except NameError :
   print('NameError: x is not defined')

# 2. Using finally block
# 3. Using else block

