# Problem-1: Class inheritence
# Create a Bus child class that inherits from the Vehicle class. The default fare charge of any vehicle is seating capacity * 100. If Vehicle is Bus instance, we need to add an extra 10% on full fare as a maintenance charge. So total fare for bus instance will become the final amount = total fare + 10% of the total fare.

# Note: The bus seating capacity is 50. so the final fare amount should be 5500. You need to override the fare() method of a Vehicle class in Bus class.


# class Vehicle:
#   def __init__(self,s_capacity=50):
#     self.s_capacity=s_capacity



#   def fare_charge(self):
#     return self.s_capacity*100 
    




# class Bus(Vehicle):
#   def fare_charge(self):
#     total_charge=super().fare_charge()
#     return .10*total_charge+total_charge



# b1=Bus()
# print(b1.fare_charge())

# Problem-2: Class Inheritence
# Create a Bus class that inherits from the Vehicle class. Give the capacity argument of Bus.seating_capacity() a default value of 50.

# Use the following code for your parent Vehicle class.


# class Vehicle:
#     def seating_capacity(self, capacity):
#         print("The seating capacity of the vehicle is", capacity)


# class Bus(Vehicle):


#     def seating_capacity(self,capacity=50):
#         print("The seating capacity of the bus is", capacity)


# b1 = Bus()
# b1.seating_capacity()


# problem-3: Write a program that has a class Point. Define another class Location which has two objects (Location & Destination) of class Point. Also define a function in Location that prints the reflection of Destination on the x axis.
# class Point:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
        



# class Location:
#     def __init__(self,location,destination):
#         self.location=location
#         self.destination=destination

#     def reflection(self):
#         print("Reflection of Destination : ",self.destination.x,-self.destination.y)    

# location=Point(4,8)
# destination=Point(6,8)
# l1=Location(location,destination)


# (l1.reflection())


# Problem-4: Write a program that has an abstract class Polygon. Derive two classes Rectangle and Triamgle from Polygon and write methods to get the details of their dimensions and hence calculate the area.

# from abc import ABC,abstractmethod
# class Polygon(ABC):


#     @abstractmethod
#     def area(self):
#         pass


# class Rectangle(Polygon):
#     def __init__(self, length, breadth):
#         self.length = length
#         self.breadth = breadth

#     def area(self):
#         return self.length * self.breadth    
    


# class Triangle(Polygon):

#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return 0.5 * self.base * self.height

# r1 = Rectangle(10, 5) 
# print("Area of Rectangle:", r1.area())
# t1 = Triangle(8, 6) 
# print("Area of Triangle:", t1.area())



# Problem-5: Write a program with class Bill. The users have the option to pay the bill either by cheque or by cash. Use the inheritance to model this situation.

# class Bill:
#     def __init__(self,name,a_no,amount,pin):
#         self.name=name
#         self.a_no=a_no
#         self.amount=amount
#         self.pin=pin


# class Cheque(Bill):

#     def pay(self,name,pin):
#         if(name==self.name and pin==self.pin ):
#             print("Amount paid successfully",self.amount)

#         else:
#             print("Cann't Pay it ")

# class Cash(Bill):


#     def cash(self,amount):
#         if(amount==self.amount):
#             print("Amount paid successfully",self.amount)
            
#         else:
#             print("Cann't Pay it ")



# c1 = Cheque("Rudrakshi", 1234, 5000, 1111)
# c1.pay('Rudrakshi',1111)
# c2= Cash("Rudrakshi", 1234, 5000, 1111)
# c2.cash(5000)
    

# Q-6: FlexibleDict
# As of now we are accessing values from dictionary with exact keys. Now we want to amend accessing values functionality. if a dict have key 1 (int) the even if we try to access values by giving '1' (1 as str) as key, we should get the same result and vice versa.

# Write a class FlexibleDict upon builtin dict class with above required functionality.

# Hint- dict[key] => dict.__getitem__(key)

# Ex.

# fd = FlexibleDict()
# fd['a'] = 100
# print(fd['a']) # Like regular dict

# fd[5] = 500
# print(fd[5]) # Like regular dict

# fd[1] = 100
# print(fd['1']) # actual Key is int but still trying to access through str key.
# fd['1'] = 100
# print(fd[1])




class FlexibleDict(dict):
    def __getitem__(self, key): 
         if dict.__contains__(self, key): 
            return dict.__getitem__(self, key)


         if isinstance(key, str): 
             try: 
                 int_key = int(key) 
                 if dict.__contains__(self, int_key):
                    return dict.__getitem__(self, int_key)
             except ValueError: 
                pass

         elif isinstance(key, int): 
             str_key = str(key) 
             if dict.__contains__(self, str_key): 
                 return dict.__getitem__(self, str_key)


fd = FlexibleDict()

fd['a'] = 100
print(fd['a'])

fd[5] = 500
print(fd[5])

fd[1] = 100
print(fd['1'])

fd['1'] = 200
print(fd[1])
           