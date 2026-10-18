# OOPs - object oriented programming


# The Problem : When we work on real world problems or projects, we have to deal with a lot of data and functions. So, it becomes difficult to manage all the data and functions in a single program using procedural programming(Top down approach). To solve this problem, we use OOPs concepts.


# OOP give power to the programmer to create their own data types and functions.

#  oop consists 6 principles:
# 1. Class
# 2. Object
# 3. Inheritance
# 4. Polymorphism
# 5. Encapsulation
# 6. Abstraction


# Every data type(list,string,set,tuple,etc) in the python is classes and all the variable of that data type are object of that class.  



# class : It is a blueprint , set of rules  that defines how the object of that class will behave. It is a user defined data type which contains data and function. The data is called attributes and the function is called methods.  

# There are two types of class in python :
# 1.Built in (list,string and etx )
# 2.User defined (Made by user )


# Class Basic structure:

# class name is written using pascalcase for ex: MyCar exach word should be capital


class car:
    # attributes or data
    color = "red"
    model = "XYZ"
    year = 2020
    price=1200000


    # methods

    def speed(distance,time):
        s=distance/time
        return s

wagonr=car()






    


# object

# Object is an instance(specific implemention) of the class.


# syntax of object

# objectname=classname()
# wagonr=car()



# An real life example of class and object




# In the class ,all the variable are made inside the constructor and constructor is a special function with a special power that is for using the data and anything from constructor ,you don't hve to call it expicitally ,  you can directly use it via object(bcz when we made object it trigger automatically ) .

# What is the benefit of it ?

# 1. we use it to write configration related code(For ex: We want to connect our application with database,internet , and ofcourse we will not want user to connect it by writing code ,so we will write its code in constructor so that it run).So , that its control stay with developer only. And all the other thing which control hve to you only. 

# class Atm:


    # def __init__(self):
    #     self.pin=''
    #     self.balance=0
    #     print(id(self))
    #     # self.menu()

    # def menu(self):
    #     user_input= input(""" 
    #     Hi How can I help You?
    #     1. Press 1 to create pin
    #     2. Press 2 to change pin
    #     3. Press 3 to check Balance
    #     4. Press 4 to withdraw
    #     5. Anything else to exit

    #     """)  

    #     if(user_input=="1"):
    #         #  create pin
    #         self.create_pin()

    #     elif(user_input=="2"):
    #         # change pin
    #         self.change_pin()

    #     elif(user_input=="3"):
    #         # check balance

    #         self.check_balance()


    #     elif(user_input=="4"):

    #         # withdraw

    #         self.withdraw_money()


    #     else:
    #         exit()    

    # def create_pin(self):
    #     user_pin=int(input("Enter your pin : "))
    #     self.pin=user_pin

    #     user_balance=int(input("Enter your balance : "))
    #     self.balance=user_balance


    #     print("pin created successfully")
    #     self.menu()


    # def change_pin(self):

    #     old_pin=int(input("Enter your preivous pin : "))
    #     if(old_pin==self.pin):
    #         new_pin=int(input("Enter the new pin : "))    
    #         self.pin=new_pin
    #         print(f"pin updated successfully \n Your updated pin is {self.pin} ")
    #         self.menu()

    #     else:
    #         print("You cann't change the pin")    
    #         self.menu()
            


    # def check_balance(self):

    #     user_pin=int(input("Enter your pin : "))
    #     if(user_pin==self.pin):
    #         print(f"Your current Balance is {self.balance}") 
    #     else:
    #         print("Cann't show balance as you enter the wrong pin ")    
    #     self.menu()


    # def withdraw_money(self):

    #     user_pin=int(input("Enter your pin : "))
    #     if(user_pin==self.pin):
    #           money=int(input("Enter the amount you want to withdraw : "))  
             
    #           if(money>self.balance):
    #                 print("You didn't have enough balance ")
             
    #           elif(money<=self.balance):
    #                 self.balance=self.balance-money
                         
    #                 print(f"Your updated balance is {self.balance}")  

    #     else:
    #         print("Cann't withdraw money as you enter the wrong pin ") 
       


    #     self.menu()



# obj1=Atm()



# Difference between function and method

# all the function inside the class are the methods and allthe independent method outside the function is function.



# Visit class_diagram.png for class diagram in this folder only.


# Magic Methods : They are special method having their own super power , They always look like :
# syntax :-
#  _ _ name _ _


# And using it only we can create own data type.


# Concept of self : So, lets understand the theory behind this, The golden rule of OOPS said that anything(data, function) , anything inside the class can only accessed by  that class object.

# And that restruction is solved by self , it give the power of callying another method inside the same class. 

#  SElf is our current object (proved , bcz memory adress of object we made and self is same), and whenever we called method by using obj i.e obj1.check_balance , then object itself given to method as an argument.

# It is just a convention you can change name also.

# print(id(obj1))

# Making our own data type - Fraction 

# class Fraction:

#     # Parameterised constructor
#     def __init__(self,x,y):

#         self.num=x
#         self.den=y


#     def __str__(self):
#         return '{}/{}'.format(self.num,self.den)


#     def __add__(self, other):
#         new_num=(self.num * other.den)+(other.num * self.den)
#         new_deno=self.den * other.den
#         return '{}/{}'.format(new_num,new_deno)


#     def __sub__(self, other):
#             new_num=(self.num * other.den)-(other.num * self.den)
#             new_deno=self.den * other.den
#             return '{}/{}'.format(new_num,new_deno)


#     def __mul__(self, other):
#          new_num=self.num * other.num
#          new_den=self.den * other.den

#          return '{}/{}'.format(new_num,new_den) 


#     def __truediv__(self, other):
#              new_num=self.num * other.den
#              new_den=self.den * other.num
    
#              return '{}/{}'.format(new_num,new_den)             


            


# fr1=Fraction(4,6)
# fr2=Fraction(6,8)

# print(fr1)
# print(fr1+fr2)
# print(fr1-fr2)
# print(fr1*fr2)
# print(fr1/fr2)




# When we try to print our object to know how it look ,  using print function , python doesn't know it, how object look. so it's  responsiblity of a programmer who create class to tell python , how it look bcz it only know the address of that object  and for this thing we have a special method with a special power i.e __str__.


# __str__ : So whenever we try to print obj by putting it inside print function , Python will like to know how it look, so for this python automatically will go inside this special method to know how it look and figure out it.



