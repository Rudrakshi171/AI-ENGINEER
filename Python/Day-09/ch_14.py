# File Handling : File handling refers to the process of performing operations on a file, such as creating, opening, reading, writing and closing it through a programming interface


# File Modes
# r : Read only
# w : Write
# a : Append to end
# x : Create (if does not exist)
# Can perform using open ().

# case 1 - if the file  is not present.

# f=open('sample.txt','w')
# f.write('Hello world')
# f.close()


# write multiple strings

# f=open('sample1.txt','w')
# f.write(''' Hey guys what are you going is everything going on track all good ''')
# f.write('\nIs you all getting the concept of file handling')
# f.write('\nShould i decribe it more simpler')

# f.close()


# case 2 : If the file is already present :
# It will update the old content to new content.

# f=open('sample.txt','w')
# f.write("very well done sir")
# f.close()



# How exactly open() works?

# Open() asked the os for access to a file , It doesn't load the while into memory.When we read or write , the os moves the data through memory from hdd to ram to buffer memory.Buffer is a temporary pit stop in memory while reading or writing. Close finishes the operation and flushes any unwritten data out to storage. The file always lives on your disk. RAM is just for working on it.

# Problem with w mode

# Introducing append mode

# f=open("sample.txt",'a')
# f.write("\n HOw you guys are doing ? Is everything are going on track.")
# f.close()


# Write Lines

# l=['hello \n','hi\n','how are you \n','I am fine ']

# f=open('sample.txt','w')

# f.writelines(l)

# f.close()


# Reading from files - using read()

# f=open('sample.txt','r')
# s=f.read()
# print(s)
# f.close()

# Reading upto n characters

# f=open('sample.txt','r')
# s=f.read(15)
# print(s)
# f.close()


# Reading entire using readline 
# f=open('sample.txt','r')
# print(f.readline(),end='')
# print(f.readline(),end='')

# f.close()


# Reading entire file using readline.

# f=open('sample.txt','r')

# while True:
#     data=f.readline()

#     if(data == ""):
#         break

#     else:
#         print(data,end="")

# f.close()   


# Using Context Manager (With)
# It's a good idea to close a file after usage as it will free up the resources
# If we dont close it, garbage collector would close it
# with keyword closes the file as soon as the usage is over
   
# with open('sample1.txt','w') as f:
#     f.write('Closing the file')

# with open('sample1.txt','r') as f:
#     print(f.read())

# Moving within a file - 10 char then 10 char.

# with open('sample1.txt','r') as f:
#     print(f.read(10)) # will read starting 10 character of the file.
#     print(f.read(10))  # Will read next 10 character of the file.


# Benefit ? -> To load a big file in memory?
# l1=[" Hello,world " for i in range(10000)]

# with open('sample.txt','w') as f:
#     f.writelines(l1)

# with open('sample.txt','r') as t:
#     size=100
#     while(len(t.read(size))>0):
#         print(t.read(size))

        

#         t.read(size)


# tell function : IT is mechanism to tell us till now how much text we hve processed and next text to processed .

# seek function : Using this we can point to any character in file , no matter where we are standing.


# with open('sample.txt','r') as f:
#     print(f.read(15))
#     print(f.tell())
#     print(f.seek(4))
#     print(f.read(15))
#     print(f.tell())


# with open('sample.txt','w') as f:
#     f.write("Hello guyzzz")
#     print(f.tell())
#     print(f.seek(1))
#     print(f.tell())
#     f.write("Are you exhausted today?")
#     print(f.tell())


# Problems with working in text modes.

#  1. Can't work with binary files like images.
#  2. Not good for other data types like int/float/list/tuples.

# with open('day11_closing.png','rb') as f:
#     with open('day11_closing_copy.png','wb') as t:
#         t.write(f.read())

# with open('sample.txt','w') as f:
#     f.write('5')
# with open('sample.txt','r') as f:
#     print(int(f.read())+5)

# d={
#     'name1' :'ramu',
#     'name2' : 'raju',
#     'name3' : 'kaju'
# }


# with open('sample.txt','w') as f:
#     f.write(str(d))


# with open('sample.txt','r') as f:
#     print(dict(f.read()))



# What is Json?
# JSON stands for Javascript object notation.It is universal text format understandable by any programming language.

# Serialization : It is the process of converting python data types to Json format.

# Deserialization : It is the process of converting Json format to python data types.
    

    
# Serialization using json module 

# List 

# import json

# l1=[23,45,67,"dffv",True]

# with open('demo.json','w') as f:
#     json.dump(l1,f)


# Dictionary

# import json

# d1={
#     'name1' :'ramu',
#     'name2' : 'raju',
#     'name3' : 'kaju'
# }

# with open('demo.json','w') as f:
#     json.dump(d1,f,indent=4)

# indent is used to make the json file more readable.


# Tuple

# It is store as list in json file.
# import json
# t1=(23,45,67,"dffv",True,'This is a tuple')

# with open('demo.json','w') as f:
#     json.dump(t1,f,indent=6)


#  deserialization using json module

# import json
# with open('demo.json','r') as f:
#     a=json.load(f)
#     print(a)
#     print(type(a))


# serialization of nested dictionary

# d={
#     'name':['ramu','raju','kaju'],
#     'age':[23,45,67],   
#     'is_student':[True,False,True]
# }


# Serialization of object of user defined class

# Json module does not know how to serialize user defined class objects(bcz it don't know how object will look). We have to provide a function which will convert the object to dictionary.

# class Demo:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age


# o1=Demo('ramu',23)

# # As a string
# import json

# def object_show(obj):
#     if isinstance(obj,Demo):
#         return "name-> {} age-> {}".format(obj.name, obj.age)


# with open('demo.json','w') as f:
#     json.dump(o1,f,default=object_show,indent=4)

# # deserialization of object of user defined class

# with open('demo.json','r') as f:
#     a=json.load(f)
#     print(a)
#     print(type(a))
    

# Pickling : It is the process of converting python data types to binary format.



class Demo:
    def __init__(self,name,age):
        self.name=name
        self.age=age


    def object_show(obj):
        if isinstance(obj,Demo):
            return "name-> {} age-> {}".format(obj.name,  obj.age)



o1=Demo('ramu',23)


import pickle

with open('demo.pkl','wb') as f:
    pickle.dump(o1,f)

with open('demo.pkl','rb') as f:
    a=pickle.load(f)

print(a.object_show())    


# Pickle vs Json

#  Pickle lets the user to store data in binary format and Json lets the user to store data in text format.
 
#  Pickle is faster than Json. Pickle can store any python data type but Json can store only limited data types.
#  Pickle is not human readable but Json is human readable.