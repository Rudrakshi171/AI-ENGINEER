# creating line and points data type.

# class Points:

#     def __init__(self,x,y):
#         self.x_cod=x
#         self.y_cod=y

#     def __str__(self):
#         return '<{},{}>'.format(self.x_cod,self.y_cod)

#     def euclidean_distance(self,other):
#         return ((other.x_cod-self.x_cod)**2 + (other.y_cod - self.y_cod )**2)**0.50

#     def coordinate_distance(self):
#         return ((self.x_cod)**2 +(self.y_cod)**2 )** 0.50
#         # or
#         # return (self.euclidean_distance(Points(0,0)))


# class line:

#     def __init__(self,a,b,c):
#         self.a=a
#         self.b=b
#         self.c=c


#     def __str__(self):
        
#         return '{}x + {}y + {}=0'.format(self.a,self.b,self.c)    


#     def point_on_line(line,Points):
#         if line.a*Points.x_cod +line.b*Points.y_cod +line.c==0:
#             return "lies on the line"
#         else:
#             return "does not lie on the line"

#     def shortest_distance(line,Points):
#         return abs( line.a*Points.x_cod + line.b*Points.y_cod + line.c)/((line.a)**2 + (line.b)**2)**0.5





              

# p1=Points(3,5)
# p2=Points(-2,-6)
# print(p1)
# print(p2)
# print(p1.euclidean_distance(p2))
# print(p1.coordinate_distance())


# l1=line(1,1,-2)
# p1=Points(4,1)
# print(l1)
# print(p1)
# print(l1.point_on_line(p1))
# print(l1.shortest_distance(p1))




# Reference variable

# It holds the objects.
# We can create objects without reference variable as well.
# An object can hve multiple reference varible.
# assigning a new reference variable to an existing object does not create a new object.

# for example :

# class Person:

#     def __init__(self):
#         self.name='nitish'
#         self.gender='male'


# Person()   Object without a reference
# p=Person()  Object with a reference 
    
# Multiple ref 

# p=Person()
# q=p

# print(id(p))
# print(id(q))
# Have the same address

# But it will not as it is not multiple ref

# p=Person()
# q=Person()
# print(id(p))
# print(id(q))

# change attribute value with the help of 2nd object.

# q.name="Bro"
# print(p.name)
# print(q.name)
 
 # Always Be mindful while making multiple refrence variable  changing one value will reflect in other also .    


# Pass by reference 

# class Person:

#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

        

# def greet(person):

#     print('Hi my name is ',person.name,'and I am ',person.age,'years old.')
#     p1=Person("Ankita",'45')
#     return p1

        

# p=Person("Ankita",45)
# We can pass object as a parameter to the function and return it also .
# greet(p)


# Object are mutable.
 
#  Instance variable : It is special kind of variable ,  whoese values are different for each object.

# class Sample:

#     def __init__(self,name,country):
#         self.name=name
#         self.country=country

# s1=Sample('abc','india')        
# s2=Sample('xyz','america')

        
# NOte: WE should always keep our variable(attribute) private . So , That it cannot accessed by anyone by adding double underscore at the starting(__).

# But its private do not work same as java, when we add underscore at starting and made anything private it store like that ( _classname__variablename), if someone try to made changes by using this it will change.


# But if someone really needs your private data for further functioning , how will they get ?

# To solve this problem python introduce getter and setter methods , getter is used to see  the value of private variable and setter is used to update the value.
# and this process is called ecapsulation.

# Encapsulation is about protecting data inside a class.

# It means keeping data (properties) and methods together in a class, while controlling how the data can be accessed from outside the class.


# for example : 

# class Sample:

#     def __init__(self,name,country):
#         self.name=name
#         self.__country=country

#     def get_country(self):
#         return self.__country

#     def set_country(self,new_country):
#         self.__country=new_country
#         return self.__country
    
        

# s1=Sample('abc','india')        
# s2=Sample('xyz','america')

# print(s1.set_country("pune"))
# # But same problem ou will face so to handle it made your setter method carefully.
# print(s1.get_country())



# Collection of Objects

# list of objects

class Person:
    counter=1

    def __init__(self,name,gender):
        self.name=name
        self.gender=gender
        self.id_no=Person.counter
        Person.counter+=1

p1=Person('nitish','male')
p2=Person('ankit','male')
p3=Person('ankita','female')

# l=[p1,p2,p3]

# for i in l:
#     print(i)


# Dictionary of objects

d={'p1':p1,'p2':p2,'p3':p3}

for i in d:
    print(i,d[i])
    print(d[i].name)
    print(d[i].id_no)
    print(Person.counter)

#  But now you want to give special ids to each object , the first thing will come in your mind yes we can do that using counter approach but it will not work bcz every object trigger class individually.  
        

# And cid of each object are not communicating with each other as it is instance variable. 

# And this problem are solved by static variable as value of its are same for each object.
# ANd also static variable are variable of class where as instance variable are variable of object.

# we can also apply private to static variable.

# and for using getter setter you can add @staticmethod decorator above it.

# and these functions are utility function you donot need to create object for them.