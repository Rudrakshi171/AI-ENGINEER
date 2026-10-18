# class Relationships
# 1.Aggregation
# 2.Inheritance

# Aggregation(hv Has a relationship) : IT means one class owns the other class . For example : class passenger owns the class seat.

class Passenger:

    def __init__(self,name,age,nationality,seat):
        self.name=name
        self.age=age
        self.nationality=nationality
        self.seat=seat


    def display(self):
        print(self.seat.s_no,self.seat.get_seat_type(),self.name,self.age,self.nationality)    


class Seat:
    def __init__(self,s_no,s_type):
        self.s_no=s_no
        self.__s_type=s_type
        # using aggragation another cann't accessed private variable without using getter and setter methods.

    def get_seat_type(self):
        return self.__s_type    

s1=Seat("23A","Business")        
p1=Passenger("Rudra","54","indian",s1)

p1.display()

# And in class diagram we can show agreegation by drawing a diamond on the the line between them , towards which class is owning another one.

# Inheritance

# Inheritance is a process in which child class inherit the property of parent class.Property can be a data and methods.


# Example : 

# class User:

#     def  __init__(self):
#         self.name="Rahul"
#         self.gender="male"

#     def login(self):
#         print("Login Successfully")    


# class Student(User):
# #  student class inheriting class user
#     def enroll(self):
#         print('Enroll into the course')

# u1=User()
# s1=Student()

# print(s1.name)
# print(s1.gender)

# (s1.enroll())

# Make sure when you are inheriting parent class do not define constructor in child class  ,then it will not the property of parent class as it search constructor in child then parent , if it found in child it will not move further.


# In the class diagram  it have triagle symbol btw the line towards parent class.

# What gets inherieted ?
# Constructor
# Non Private Attributes
# Non private Methods

# class Parent:

#     def __init__(self,num):
#         self.__num=num

#     def get_num(self):
#         return self.__num
        

# class Child(Parent):

#     def show(self):
#         print("This is in child class")        

# son=Child(100)        
# print(son.get_num())#We can get private data through getter method like we do here .
# son.show()

# Method overriding : It is a process where you hve same method in parent class as well as child class , and on calling it , method in child class will execute.

# Example 

# class Phone:
#     def __init__(self,price,brand,camera):
#         print("Inside phone constructor")

#         self.__price=price
#         self.brand=brand
#         self.camera=camera

#     def buy(self):
#         print("Buying a phone")    

# class SmartPhone(Phone):
#     def buy(self):
#         print("Buying a smartphone")        



# s=SmartPhone(2000,"Apple",11)
# s.buy()


#  Super Keyword : It is used to call the parent method.It is used only inside the child class.
        

# class Phone:
#     def __init__(self,price,brand,camera):
#         print("Inside phone constructor")

#         self.__price=price
#         self.brand=brand
#         self.camera=camera

#     def buy(self):
#         print("Buying a phone")    

# class SmartPhone(Phone):
#     def buy(self):
#         print("Buying a smartphone") 
#             #    Synta to call parent ka buy method.
#         super().buy()    



# s=SmartPhone(2000,"Apple",11)
# s.buy()        


# class Phone:
#     def __init__(self,price,brand,camera):
#         print("Inside phone constructor")

#         self.__price=price
#         self.brand=brand
#         self.camera=camera

       

# class SmartPhone(Phone):
#     def __init__(self, price, brand, camera,os,ram):
#         print("Inside smartphone constructor")

#         super().__init__(price, brand, camera)
#         self.os=os
#         self.ram=ram
#         print("Inside smartphone constructor")



# s=SmartPhone(20000,"Apple",11,'android',4)
# s.buy()




# TYpe of Inheritance 

# 1. Single Inheritance
# 2.Multilevel Inheritance
# 3. Hiererchical Inheritance (one parent, multiple child)
# 4.Multiple Inheritance(Diamond Problem)
# 5.Hybrid Inheritance



# Polymorphism : Having multiple choices

# Method Oridding
# method overloading
# Operator overloading


# method overloading : code look more cleaner and increase readability.It is not support in python.

# It is a process in which you will have same name multiple function in same class but different parameter
# class Shapes:
#     def area(self,radius):
#         return 3.14*radius*radius

#     def area(self,l,b):
#         return l*b



# Abstraction 
# Abstraction is the process which hide complex things .
#  it hve  atleast one abstract method inside the class. 
# abstract method is the method which do not hve anything inside it.


from abc import ABC,abstractmethod
class BankApp(ABC):
    def database(self):
        print("Connected to database ")


    @abstractmethod
    def security(self):
        pass

class MobileApp(BankApp):
    def mobile_login(self):
        print("Login into mobile")        

    def security(self):
        print('Mobile security')   


m1=MobileApp()

m1.database()

# Using abstraction higher class can make do things by lower classes for inherieting them.

# You cann't make object of this class.

