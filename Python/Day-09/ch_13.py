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

# try:
#     with open('filesssss.txt','r') as f:
#      print(f.read())

#      print(x)
# except FileNotFoundError:
#    print("File not found")
# except NameError:
#    print('NameError: x is not defined')
# except Exception as e:
#    print("An error occurred:", str(e))   

# 2. Using finally block
# We used to write that code which we want to execute whether exception occurs or not in the finally block.

 
# 3. Using else block

# try:
#     with open('file.txt','r') as f:
#         print(f.read())
# except FileNotFoundError:
#     print("File not found")
# except Exception as e:
#     print("An error occurred:", str(e))


# else:
#     print("File read successfully")

# Else block is executed when there is no exception in the try block. It is optional.


# Raise block : Used to throw an exception if a condition is not met. It is used to create custom exceptions.It is like throw in java.


# class Bank:

#     def __init__(self,balance):
#         self.balance=balance

#     def withdraw(self,amount):
#         if amount<0:
#             raise Exception("Amount cannot be negative")    

#         if self.balance<amount:
#             raise Exception("Insufficient balance") 

#         self.balance-=amount

# obj=Bank(10000)

# try:
#     obj.withdraw(15000)
# except Exception as e:
#     print("Error:", str(e))

# else:
#     print("Withdrawal successful. Remaining balance:", obj.balance)        



# Creating custom exception class

# Note : Custom exception class should be inherited from the base class Exception.

# class Myexception(Exception):
#     def __init__(self,message):
#         print(message)

    


# class Bank:
#     def __init__(self,balance):
#         self.balance=balance

#     def withdraw(self,amount):
#         if(amount<0):
#             raise Myexception("Amount cannot be negative")

#         if(self.balance<amount):
#             raise Myexception("Insufficient balance")

#         self.balance-=amount

# obj=Bank(100000)

# try:
#     obj.withdraw(-15000000)

# except Myexception as e:
#     pass

# else:
#     print(obj.balance)



# ques1 :  Exception Handling — ATM Withdrawal
# Difficulty: Easy to Medium

# Create a Python program for an ATM withdrawal system.
# 1. Create a class Bank with an attribute balance.
# 2. Create a method withdraw(amount) that deducts the amount from the balance.
# 3. Handle these exceptions:
#    - If the withdrawal amount is greater than the balance, display "Insufficient balance".
#    - If the user enters a non-numeric amount, handle the ValueError.
# 4. Use else to display the remaining balance if the withdrawal is successful.
# 5. Use finally to display "Thank you for using our ATM" whether an exception occurs or not.



# class Bank:
#     def __init__(self,balance):
#         self.balance=balance

#     def withdraw(self,amount):


#         if (type(amount)!=int and type(amount)!=float):
#                     raise ValueError("Amount must be a number") 


#         if amount<0:
#                     raise Exception("Amount cannot be negative") 
        


#         if self.balance<amount:
#             raise Exception("Insufficient balance")


        


#         else:
#             self.balance-=amount
#             return self.balance



# obj1=Bank(1000)
# try:
#     obj1.withdraw("abc")

# except Exception as e:
#     print("Error:", str(e))

# finally:
#     print("Thank you for using our ATM")


# Q2. Custom Exception — Student Marks Validation
# Difficulty: Medium

# Create a custom exception class named InvalidMarksError for a student marks validation program.
# 1. The custom exception class must inherit from Exception.
# 2. Create a class Student with attributes name and marks.
# 3. Create a method validate_marks() that:
#    - Raises InvalidMarksError if marks are less than 0.
#    - Raises InvalidMarksError if marks are greater than 100.
#    - Otherwise, displays "Marks are valid".
# 4. Use try and except to handle the custom exception.
# 5. Use else to display the student's name and marks if validation succeeds.


class InvalidMarksError(Exception):
    def __init__(self,message):
        print(message)



class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def validate_marks(self):
        if self.marks<0:
            raise InvalidMarksError("Marks cann't be less than 0")

        if(self.marks>100):
            raise InvalidMarksError("Marks cann't greater than 100")

        if(self.marks>=0 and self.marks<=100):
          print("Marks are valid")
          print("Name : " ,self.name,"Marks :",self.marks)

        

            




obj=Student("Arush",-100)


try:
    obj.validate_marks()

except InvalidMarksError as e:
    print(str(e))    








