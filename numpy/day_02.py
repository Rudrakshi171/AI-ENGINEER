import numpy as np
#  Numpy arrays vs Python lists 

# 1. Speed
# List

# a=[i for i in range(10000000)]

# b=[i for i in range(10000000,20000000)]

# c=[]
# import time


# start=time.time()
# for i in range(len(a)):
#     c.append(a[i]+b[i])
    
# print("Time taken by list: ",time.time()-start)



# Numpy

# a=np.arange(10000000)
# b=np.arange(10000000,20000000)
# import time

# start=time.time()
# c=a+b
# print("Time taken by numpy: ",time.time()-start)

# On the same machine, numpy is 10 times faster than list.

# 2. Memory

# list

# a=[i for i in range(10000000)]

# import sys

# # print(sys.getsizeof(a))


# # numpy

# a=np.arange(10000000,dtype=np.int16)
# print(sys.getsizeof(a)) 

# on the same machine, comparing the memory size of a list and numpy array , difference is not that much but we can reduce it by changing the dtype of numpy array. 


# numpy is more convienient to use than list. It has many built-in functions which can be used to perform operations on arrays.


# Advance indexing and slicing

# a=np.arange(24).reshape(6,4)



# 1. Fancy indexing : In fancy  indexing , we can access any element of the array by simply passing the index  in the list .

# print(a[[0,2,3,4]])
# print(a[:,[0,2]])


# 2. boolean indexing : In boolean indexing , we can access any element of the array by simply passing the boolean array of same shape as the original array.


# a=np.random.randint(1,100,24).reshape(6,4)


# find all the elements which are greater than 50

# print(a[a>50])

# find all the elements which are even

# print(a[a%2==0])


# find all the elements which are odd

# print(a[a%2!=0])

# find all the elements which are greater than 50 and even

# print(a[(a>50) & (a%2==0)])




# Broadcasting : In broadcasting , we can perform operations on arrays of different shapes. Numpy automatically expands the smaller array to match the shape of the larger array.


# Broadcasting Rules
# 1. Make the two arrays have the same number of dimensions.

# If the numbers of dimensions of the two arrays are different, add new dimensions with size 1 to the head of the array with the smaller dimension.
# 2. Make each dimension of the two arrays the same size.

# If the sizes of each dimension of the two arrays do not match, dimensions with size 1 are stretched to the size of the other array.
# If there is a dimension whose size is not 1 in either of the two arrays, it cannot be broadcasted, and an error is raised.


# a=np.arange(12).reshape(3,4)
# b=np.arange(4)

# print(a+b)




# a=np.arange(12).reshape(3,4)
# b=np.arange(3)
# will give error because the shape of a is (3,4) and shape of b is (3,) and they cannot be broadcasted.


# print(a+b)



# a=np.arange(4).reshape(4,1)
# b=np.arange(4).reshape(1,4)

# print(a+b)


# a=np.arange(4).reshape(2,2)
# b=np.arange(1)

# print(a+b)                       



# mathematical functions : Numpy has many built-in mathematical functions which can be used to perform operations on arrays and using these function you can calculate any mathematical formula.

# sigmoid function : 1/(1+e^-x)


# def sigmoid(x):
    
#     return 1/(1+np.exp(-x))


# a=np.arange(20)

# sigmoid_a=sigmoid(a)
# print(sigmoid_a)



# MEAN squared error : MSE = 1/n * sum((y_pred - y_true)^2)

# def mse(y_true,y_pred):
#     return np.mean((y_pred-y_true)**2)

# actual_array=np.random.randint(1,100,10)
# predicted_array=np.random.randint(1,100,10)

# print(mse(actual_array,predicted_array))





# Binary Cross Entropy : BCE = -1/n * sum(y_true * log(y_pred) + (1-y_true) * log(1-y_pred))


# def bce(y_true,y_pred):
#     return  -np.mean(y_true*np.log(y_pred)+(1-y_true)*np.log(1-y_pred))

# actual_array=np.random.randint(0,2,10)
# predicted_array=np.random.uniform(0.01,0.99,10)

# print(bce(actual_array,predicted_array))





# Categorical Cross Entropy : CCE = -1/n * sum(y_true * log(y_pred))


# def cce(y_true,y_pred):
#     return -np.mean(np.sum(y_true*np.log(y_pred),axis=1))

# actual_array=np.random.randint(0,2,9).reshape(3,3)
# predicted_array=np.random.uniform(0.01,0.99,9).reshape(3,3) 
# print(cce(actual_array,predicted_array))




# Working with missing values

# a=np.array([1,2,3,np.nan,5,np.nan,7])
# print(a)

# print(a[~np.isnan(a)])  # check for nan values


# Plotting Graphs


import matplotlib.pyplot as plt


# graph of y=x i.e. a straight line passing through the origin with slope 1.
# x=np.linspace(-10,10,100)
# y=x
# plt.plot(x,y)
# plt.show()



# graph of y=x^2 i.e. a parabola passing through the origin with vertex at (0,0).

# x=np.linspace(-10,10,100)
# y=x**2
# plt.plot(x,y)
# plt.show()



# graph of y=sin(x) i.e. a sine wave passing through the origin .

# x=np.linspace(-10,10,100)
# y=np.sin(x)
# plt.plot(x,y)
# plt.show()




# graph of y=xlog(x) i.e. a logarithmic curve passing through the origin.

# x=np.linspace(0.1,10,100)
# y=x*np.log(x)
# plt.plot(x,y)
# plt.show()




