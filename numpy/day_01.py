# What is numpy ?
# NumPy is a Python library used for working with arrays.It also has functions for working in domain of linear algebra, fourier transform, and matrices.






# Why use numpy ?
# In Python we have lists that serve the purpose of arrays, but they are slow to process.


# NumPy aims to provide an array object that is up to 50x faster than traditional Python lists.

# The array object in NumPy is called ndarray, it provides a lot of supporting functions that make working with ndarray very easy.

# Arrays are very frequently used in data science, where speed and resources are very important.




# Which Language is NumPy written in?
# NumPy is a Python library and is written partially in Python, but most of the parts that require fast computation are written in C or C++.



# Creating numpy arrays
import numpy as np


# 1-D array(vector)
# arr1=np.array([2,4,6,8,10])
# print(arr1)
# print(type(arr1))


# 2-d array(matrix)
# arr2=np.array([[1,3,5,7,9],[2,4,6,8,10]])
# print(arr2)
# print(type(arr2))


# 3-d array(tensor)

# arr3=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
# print(arr3)
# print(type(arr3))




# dtype of array : By using dtype parameter we can define the data type of array element .

arr4=np.array([2,3,4,5,6],dtype='bool')
print(arr4)
print(type(arr4))



# arange() function : It work line the range function in python.

# arr5=np.arange(2,21,2)
# print(arr5)


# with reshape(rows,columns) function

# arr6=np.arange(1,16).reshape(3,5)
# print(arr6)


# np.ones()  and np.zeros() function

# It is used to intialize the array with 1's and 0's respectively.


# arr7=np.ones((3,4))
# print(arr7)

# arr8=np.zeros((4,8))
# print(arr8)




# np.random.random() function 
# arr9=np.random.random((3,6))
# print(arr9)


# np.linspace() function : it is used to create an array of evenly spaced numbers over a specified range.it takes three arguments start, stop and number of elements to be generated.


# arr10=np.linspace(20,60,15)
# print(arr10)


# np.identity() function : It is used to create a square matrix with 1's on the diagonal and 0's elsewhere. It takes one argument which is the size of the matrix.

# arr11=np.identity(6)
# print(arr11)


# Arrays in numpy are float by default. If you want to create an array of integers, you can specify the dtype as 'int' while creating the array same goes to other data types.

# a1=np.array(20)
# a2=np.arange(12,dtype=float).reshape(3,4)
a3=np.arange(16).reshape(2,2,2,2)


# print(a3)

# ndim = This attribute of array is used to get the number of dimensions of the array.
print("Number of dimensions in a3:", a3.ndim)



# shape = This attribute of array is used to get the shape of the array. It returns a tuple representing the dimensions of the array.
print("Shape of a3:", a3.shape)



# size = This attribute of array is used to get the total number of elements in the array.
# print("Total number of elements in a3:", a3.size)


# itemsize = This attribute of array is used to get the size of each element in the array in bytes.

# print("Size of each element in a1: ",a1.itemsize)
# print("Size of each element in a3: ",a3.itemsize)


# dtype = This attribute of array is used to get the data type of the elements in the array.
# print("Data type of elements in a1: ",a1.dtype)
# print("Data type of elements in a3: ",a3.dtype)



#  Changing datatype :  It is possible to change the data type of an existing array using the astype() method. This method creates a new array with the specified data type, leaving the original array unchanged.


# a4=a3.astype(np.float64)
# print("Data type of elements in a4: ",a4.dtype)


# a1=np.arange(12).reshape(3,4)
# a2=np.arange(12,24).reshape(3,4)


# Scalar operations : Numpy allows you to perform scalar operations on arrays. When you perform a scalar operation on an array, the operation is applied to each element of the array.


# airthmetic operations (+,-,*,/,**,//): Numpy allows you to perform arithmetic operations on arrays. When you perform an arithmetic operation on arrays, the operation is applied element-wise.


# a1=a1*2
# print(a1)

# a2=a2**3
# print(a2)



#  relational operations (<,>,<=,>=,==,!=): Numpy allows you to perform relational operations on arrays. When you perform a relational operation on arrays, the operation is applied element-wise and returns a boolean array.


# a_2=a2>10000
# print(a_2)


# vector operations : Numpy allows you to perform vector operations on arrays. When you perform a vector operation on arrays, the operation is applied element-wise and returns a new array.


# airthmetic operation 
# a_n=a1*a2
# print(a_n)


# relational operation 

# a_new=a1>=a2
# print(a_new)

# a1=np.random.random((3,3))
# print(a1)


# Array function



# a1=np.random.random((3,3))
# a1=np.round(a1*100)
# print(a1)


#  max/min/prod/sum

# print(np.min(a1))
# print(np.max(a1))
# print(np.prod(a1))
# print(np.sum(a1))

#  Now accesing  values from each column.
#  0-> col and  1->row

# print(np.prod(a1,axis=0))

# mean/median/std/var

# print(np.std(a1))


# trignometric function 

# print(np.sin(a1))
# print(np.cos(a1))


# dot product : In dot product this condition should be fulfilled in order to do dot product.


# a2=np.arange(12).reshape(3,4)

# a3=np.arange(12,24).reshape(4,3)

# print(a2)
# print(a3)

# print(np.dot(a2,a3))


# print(np.log(a2))
# print(np.exp(a2))


# Round / floor / ceil 

# print(np.round(np.random.random((2,3))*100))
# print(np.floor(np.random.random((2,3))*100))
# print(np.ceil(np.random.random((2,3))*100))


# Indexing and slicing 


# a1=np.arange(10)
# a2=np.arange(12).reshape(3,4)
# a3=np.arange(8).reshape(2,2,2)

# print(a3[0,1,0])
# print(a2[1,:])
# print(a2[:,2])
# print(a2[1:,1:3])
# print(a2[0::2,0::3])
# print(a2[::2,1::2])


# a3=np.arange(27).reshape(3,3,3)
# print(a3[0::2,:,:])
# print(a3[0,1,:])
# print(a3[2,1:,1:])
# print(a3[::2,0,::2])


# Iterating over arrays


# 1-d
# for i in a1:
#     print(a1[i])


# 2-d

# for i in a2:
#     print(a2[i])


# 3-d

# for i in a3:
#      print(a3[i])
 

#  nditer() : THis fuction is used to iterate over individual value by converting into 1 -d array then iterate over it .

# for i in np.nditer(a3):
#     print(i)                     



# Reshaping 

# reshape()



# transpose()

# print(np.transpose(a2))

# ravel  : Using this function can convert any dimensional array into 1-d. 

# print(a3.ravel())   



# Stacking : Used to combine two or more array and this can e done in two way first one is horizontal and second one is vertical splitting.
# shape should be same.


a4=np.arange(12).reshape(3,4)
a5=np.arange(12,24).reshape(3,4)

# print(np.hstack((a4,a5,a4,a5)))
# print(np.vstack((a4,a5)))


# splitting

# Horizontal splitting 

print(np.hsplit(a4,2))


# vertical splitting 
print(np.vsplit(a5,3))

