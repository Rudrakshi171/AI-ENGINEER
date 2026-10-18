# Function
# A function is a reusable block of code with a name. Instead of writing the same logic 10 times, you write it once as a function and call it 10 times.

# There is two types of functions in Python:
# 1. Built-in functions   
# 2. User-defined functions 

# user-defined functions are created by the user to perform specific tasks. They are defined using the `def` keyword followed by the function name and parentheses.

# def winner():
#     print("Congratulations! You are the winner!")


# winner()  Calling the function to execute its code


# Pailindrome using function





# def is_pailindrome(num):

#     rev=0
#     a=num
#     while(num>0):

#         rem=num%10
#         rev=rev*10+rem
#         num=num//10
    
#     if(rev==a):
#       print("The number is a palindrome")
#     else:
#       print("The number is not a palindrome")


# is_pailindrome(121)
# is_pailindrome(123)
# is_pailindrome(12321)


# Parameters and Arguments
# parameters are variables that are defined in the function definition. They act as placeholders for the values that will be passed to the function when it is called. Arguments are the actual values that are passed to the function when it is called.

# Types of arguments:
# 1. Positional arguments : In this type of argument, the values are passed to the function in the same order as the parameters are defined. The first value is assigned to the first parameter, the second value to the second parameter, and so on.

# def sum(a,b,c,d):
#    return a+b+c+d

# result=sum(1,2,3,4)
# print(result)



# 2.Default arguments : In this type of argument, the parameters are assigned default values. If the function is called without passing any value for that parameter, the default value will be used. and if a value is passed, it will override the default value.

# And also if you want to use default arguments, you must define them after the non-default arguments. Otherwise, you will get a syntax error.


# def mul(a,b,c,d=8):
#    return a+b+c+d

# result=mul(1,2,3,4)
# print(result)

# This one will give an error because the default argument is not defined after the non-default arguments.

# def sum(a,b,d,c=8):
#    return a+b+c+d

# result=sum(1,2,3,4)
# print(result)



# 3. Keyword arguments : In this type of argument, the values are passed to the function using the parameter names. This allows you to pass the values in any order, as long as you specify the parameter names.

 # Keyword arguments 

# def greet(name,age):
#     print(f"Hello {name}, you are {age} years old.")

# greet(age=25,name="John") 

# Note: In this also if you want to use keyword arguments, you must define them after the non-keyword arguments. Otherwise, you will get a syntax error.



#  *args and **kwargs are special python keywords that are used to pass a variable number of arguments to a function. 


#  *args is used to pass a variable number of non-keyword arguments to a function. It allows you to pass any number of arguments to the function, and they will be collected into a tuple.


# def multiply(a,b):
#     return a*b 

# result=multiply(2,3,4,5,6)  

# print(result)

 





# now if someone  said you to make a function that can take as much input as they want and multiply them all, then we can use *args to achieve that.

# def multiply(*args):

#     product=1
#     for i in args:
#         product*=i
#     return product

# multiply_result=multiply(2,3,4,5,4,2,10)
# print(multiply_result) 
 

# example 2
# def table(*args):
    
#     for i in args:
#         for j in range(1,11):
#             print(i,"*",j,"=",i*j)




# table(2,3,4,5,6,7,8,9,10)


# Getting documentation of a function

# print(pow.__doc__)  


#  **kargs is used to pass a variable number of keyword arguments to a function. It allows you to pass any number of keyword arguments to the function, and they will be collected into a dictionary.

# Points to be remember :  order of the arguments in a function should be as follows:
# (normal arguments, *args, default arguments, **kwargs)

# And words args and kwargs are just a convention, you can use any name you want, but it is recommended to use args and kwargs for better readability.  

# def student_info(**kwargs):


#     for(key,value) in kwargs.items():
#         print(f"{key} : {value}")

# student_info(name="Rudra",age=20,course="Python",college="XYZ College")


# How function are excecuted in the memory.

# When we execute the program , it skip the fuction and move to the non - function code , then it go back to the fuction and make a seprate area/block(it act as independent program) and  work on that only till it complete and after it work is done it will vanish from memory.


# Some time some fuction do not return anything and then passed none by default.


# def sum(a,b):

#     print(a+b)

# print(sum(4,6))    


# scope of variable in python

# There is two type of variable exixt in the program i.e, 1.local variable : variable inside the function,cann't used outside the function. 
# 2. Global variable : These are the varible in the main program and can used anywhere in the program but can not change it but using global keywords you can change it but not a good practice  .

# def f(y):
#     global x

#     x+=2
# x=6
# f(x)
# print(x)    


# Python also treats fuction as first class citizen , it act like other data types, you can assign a function to a variable and then call it using that variable and also function can work as other data types.


# a=f
# a(5)
# print(type(a))  # Output: <class 'function'>

# Normal function


# def square(x):
#     return x**2


# num=int(input("Enter the number : "))
# print(square(num))




#  lambda function : A lambda function is a small anonymous(means which do not have a name) function 

# syntax of lambda function -> lambda arguments : expression

# example of lambda function
# 1.
# square=lambda a:a**2
# print(square(5))  

# # 2.

sum=lambda a,b:a+b
print(sum(5,6)) 



# # 3.

# a=lambda s1:'a' in s1
# print(a("Rudra"))

# # 4.

# b=lambda s1:'even' if s1%2==0 else 'odd'
# print(b(5))  # Output: odd



# Difference between normal function and lambda function:

# 1.no name
# 2. lambda has no return value(infact,returns a function)
# 3.not reusable

# then why use lambda functions?

# They are used with HOF(higher order function)



# HOF : It is a function that takes another function as an argument or returns a function as a result. In Python, functions are first-class citizens, which means they can be passed around and used as arguments just like any other object (string, int, float, list, and so on).


# Example

# def cube(x):
#     return x**3


# def trasformation(f,l):
#     new_list=[]
#     for i in l:
#         new_list.append(f(i))
#     return new_list

# print(trasformation(cube,[1,2,3,4,5]))  # Output: [1, 8, 27, 64, 125]

# And if i want to perform square so instead of creating a new function for square, i can use lambda function to do that.




# def trasformation(f,l):
#     new_list=[]
#     for i in l:
#         new_list.append(f(i))
#     return new_list

# print(trasformation(lambda x: x**2, [1,2,3,4,5]))
  # Output: [1, 4, 9, 16, 25]


# Here are three higher order functions in Python: map(), filter(), and reduce().


# map() : It is a built-in function that takes a lambda function and an iterable as arguments and applies the function to each item in the iterable, returning a new iterable (map object) with the results. The map() function is often used to transform data in a concise and readable way.


# squring a list of numbers using map() and lambda function


# map(lambda x:x**2,[1,2,3,4,5])  # Output: <map object at 0x7f8c8c8c8c8c>
# list(map(lambda x:x**2,[1,2,3,4,5]))  # Output: [1, 4, 9, 16, 25]


# map(lambda x:"even" if(x%2==0) else "odd",[2,3,4,5,6,7,8,9])
# print(list(map(lambda x:"even" if(x%2==0) else "odd",[2,3,4,5,6,7,8,9])))


# filter : IT is a built-in function that takes a lambda function and an iterable as arguments and applies the function to each item in the iterable, returning a new iterable (filter object) with only the items that return True. The filter() function is often used to filter data based on certain conditions.


# list(filter(lambda x:x%2==0,[1,2,3,4,5,6,7,8,9]))  # Output: [2, 4, 6, 8]




# reduce: It is a built-in function that takes a lambda function and an iterable as arguments and applies the function cumulatively to the items in the iterable, returning a single value.


#  The reduce() function is often used to perform calculations on a list of numbers or to combine data in a specific way. 

# reduce()

# The reduce() function is not available in Python 3 by default, but it can be imported from the functools module.


# import functools

# print(functools.reduce(lambda x,y:x+y,[1,2,3,4,5]) ) 

# print(functools.reduce(lambda x,y:x*y,[1,2,3,4,5]))  



