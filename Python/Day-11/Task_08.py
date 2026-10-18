# Q1:Count number of instances of a class created in Python?
# Example: Say Car is any class.

# maruti = Car()
# bmw = Car()
# honda = Car()
# So after creating above instances. We want to count how many instances are created of Car class.

# For above example no of instances = 3.

# Write a program for above problem.


# class Car:
#     counter=0
#     def __init__(self):
        
#         Car.counter+=1


# maruti = Car()
# bmw = Car()
# honda = Car()
# print(Car.counter)


# Q-2: Create a deck of cards class. Internally, the deck of cards should use another class, a card class. Your requirements are:
# The Deck class should have a deal method to deal a single card from the deck
# After a card is dealt, it is removed from the deck.
# There should be a shuffle method which makes sure the deck of cards has all 52 cards and then rearranges them randomly.
# The Card class should have a suit (Hearts, Diamonds, Clubs, Spades) and a value (A,2,3,4,5,6,7,8,9,10,J,Q,K)
# Deck Class

# It is class of all possible cards in a deck. Total 52 cards.
# Methods - deal() it will take out one card from the deck of cards.
# Deck of cards should get shuffeled while creating the deck object.
# no of cards remaining in deck - <number> should dsiplay on printing any deck object.
# Card class

# It is a class of card
# Atrributes - suit and value
# <suit> of <value> should dsiplay on printing any card object.
# import  random

# class Card:
#     def __init__(self,suit,value):
#         self.suit=suit
#         self.value=value

#     def __str__(self):
#         return '{} of {}'.format(self.suit,self.value)
            

# class Deck:
#     def __init__(self):
#         self.cards=[]
#         suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
#         values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

#         for suit in suits:
#             for value in values:
#                 self.cards.append(Card(suit,value))
#                 # we are creating card object using card class
#         random.shuffle(self.cards)

#     def deal(self):
#         return self.cards.pop()

#     def __str__(self):
#         return 'No of cards remaining in deck - {}'.format(len(self.cards))    




# deck = Deck()

# print(deck)

# card1 = deck.deal()
# print(card1)

# print(deck)



# Q-3: Find the area of a rectangle.
# Approach:

# The class name should be Rectangle.
# The constructor should accept two parameters length and height but you can't pass the values directly to it while creating the constructor. E.g., rectangle = Rectangle(length=10, height=8) <-- you can't do that while creating the instances.
# Create a method called area() which has no parameters.
# Create a method called is_square() which also has no parameters. Return True if the rectangle is a square otherwise return False.
# If you are using a if-else block inside the is_square() method, then use the one-linear syntax.


# class Rectangle:

#     l=0
#     h=0

#     def __init__(self):
#         self.length=Rectangle.l
#         self.height=Rectangle.h
        


#     def area(self):
#         return  self.length*self.height
        


#     def is_square(self):
#         return self.length==self.height
                 

       



# Rectangle.l=12
# Rectangle.h=12

# obj1=Rectangle() 

# print(obj1.area())
# print(obj1.is_square())

# Q-4: Problem 4
# Statement: Write a program that uses datetime module within a class. Enter manufacturing date and expiry date of the product. The program must display the years, months and days that are left for expiry.
# import datetime 

# class Product:

#     def __init__(self,m_date,expiry_date):
#         self.m_date=m_date
#         self.expiry_date=expiry_date


#     def display(self):
#         d=self.expiry_date - datetime.date.today() 
#         years=d.days//365
#         days=d.days%365

#         months = days // 30
#         days = days % 30

#         print("Time left for expiry:", years, "years", months, "months", days, "days")




# m_date=(input("Enter manifacturing date (YYYY-MM-DD) :  ") )
# expiry_date=(input("Enter Expiry date (YYYY-MM-DD): "))   


# m_date = datetime.date.fromisoformat(m_date)
# expiry_date = datetime.date.fromisoformat(expiry_date)

# p1 = Product(m_date, expiry_date)
# p1.display()


# Q-5: Problem 5
# Statement: A university wants to automate their admission process. Students are admitted based on the marks scored in the qualifying exam. A student is identified by student id, age and marks in qualifying exam. Data are valid, if:

# Age is greater than 20
# Marks is between 0 and 100 (both inclusive)
# A student qualifies for admission, if

# Age and marks are valid and
# Marks is 65 or more
# Write a python program to represent the students seeking admission in the university. The details of student class are given below.

# image-1.png


# class Student:

#     def __init__(self):
#         self.__s_id=None
#         self.__marks=None
#         self.__age=None

#     def validate_age(self):
#         if(self.__age>20):
#             return True
#         else:
#             return False

#     def validate_marks(self):
#         if(self.__marks>=0 and self.__marks<=100):
#             return True
#         else:
#             return False 

#     def check_qualification(self):
#         if(self.validate_marks()==True and self.validate_age()==True):
#             if(self.__marks>=65 ): 
#                 return True
#             else:
#                 return False 

#         else:
#             return False


#     def set_values(self,s_id,age,marks):
#         self.__s_id=s_id
#         self.__marks=marks
#         self.__age=age       


#     def get_values(self):
#         return self.__s_id , self.__age ,self.__marks


# s1=Student()

# s1.set_values(23,32,69)
# print(s1.get_values())
# print(s1.check_qualification())

        

# Q-6: Ice-Cream Scoops and Bowl shop
# Create a class Scoop which has one public property flavor and one private proptery price. Take flavor values during object creation.

# Create a class Bowl with private prperty scoop_list which will have list of scoopd object.

# Create a method add_scoops in Bowl class which will add any no of Scoop objects given as parameter and store it in scoops_list.

# Make getter and setter method for price property.

# Make a method display to display flavour and price of each Scoop in scoop_list and print total price of the bowl by adding all flavour scoops prices.

# Make a method sold in both Scoop class and Bowl class to print no of quantity sold.

class Scoop:
    def __init__(self, flavor, no_of_scoop=1):
        self.flavor = flavor
        self.no_of_scoop = no_of_scoop
        self.__price = None
        self.quantity = 0

    def Set_price(self, price):
        self.__price = price

    def Get_price(self):
        return self.__price

    def sold(self):
        self.quantity += 1
        print(self.flavor, "quantity sold:", self.quantity)


class Bowl:
    def __init__(self, max_scoops=3):
        self.max_scoops = max_scoops
        self.__scoop_list = []

    def add_scoops(self, *scoops):

        current_scoops = 0

        for i in self.__scoop_list:
            current_scoops += i.no_of_scoop

        for scoop in scoops:

            if current_scoops + scoop.no_of_scoop <= self.max_scoops:
                self.__scoop_list.append(scoop)

                for i in range(scoop.no_of_scoop):
                    print(scoop.flavor, "added")

                current_scoops += scoop.no_of_scoop

            else:
                print("Bowl is full")

    def display(self):
        total = 0

        for i in self.__scoop_list:
            print("Flavor :", i.flavor)
            print("Price :", i.Get_price())

            total += i.Get_price()

        print("Total price of bowl:", total)

    def sold(self):
        print("Total quantity of scoops sold:", len(self.__scoop_list))