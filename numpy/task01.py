import numpy as np

# Q-1 Create a null vector of size 10 but the fifth value which is 1.
# arr1=np.zeros(10)
# arr1[4]=1
# print(arr1)



# Q-2 Ask user to input two numbers a, b. Write a program to generate a random array of shape (a, b) and print the array and avg of the array.
# a=int(input("Enter the first number : "))
# b=int(input("Enter the second number : "))
# arr2=np.random.random((a,b))

# print(arr2)
# print(np.mean(arr2))


# Q-3 Write a function to create a 2d array with 1 on the border and 0 inside. Take 2-D array shape as (a,b) as parameter to function.
# def random_array(a,b):
    
#     arr3=np.ones((a,b))
#     arr3[1:-1,1:-1]=0
#     return arr3

# a=int(input("Enter the first number : "))
# b=int(input("Enter the second number : "))

# print(random_array(a,b))


# Q-4 Create a vector of size 10 with values ranging from 0 to 1, both excluded.
# arr4=np.linspace(0,1,12)
# arr4=np.delete(arr4, [0, -1])
# print(arr4)



# Q-5 Can you create a identity mattrix of shape (3,4). If yes write code for it.
# arr5=np.zeros((3,4))
# arr5[[0,1,2],[0,1,2]]=1
# print(arr5)



# Q-6: Create a 5x5 matrix with row values ranging from 0 to 4.
# arr6=np.tile(np.arange(5),(5,1))
# print(arr6)


# Q-8: Consider a (6,7,8) shape array, what is the index (x,y,z) of the 100th element?
# arr7=np.arange(1,337).reshape(6,7,8)

# print(arr7)
# print(np.where(arr7==100))


# q-9 You are given a space separated list of numbers. Your task is to print a reversed NumPy array with the element type float.
# **Input Format:**

# A single line of input containing space separated numbers.

# **Output Format:**

# Print the reverse NumPy array with type float


# arr9 = np.array(input().split(), dtype=float)

# print(arr9[::-1])


# Q-10: Elements count
# Count the number of elements of a numpy array.

# arr10=np.array([2,5,6,7,9,12])

# print(arr10.size)  



# Q-11: Softmax function
# Create a Python function to calculate the Softmax of the given numpy 1D array. The function only accepts the numpy 1D array, otherwise raise error.

# σ(z⃗ )i=ezi∑Kj=iezj
# def softmax_function(actual_array):
#     return np.exp(actual_array)/np.sum(np.exp(actual_array), axis=0)


# actual_array=np.array([86.03331084, 37.7285648, 48.64908087, 87.16563062, 38.40852563, 37.20006318])
# print(softmax_function(actual_array))


# Q-12: Vertical stack
# Write a python function that accepts infinite number of numpy arrays and do the vertical stack to them. Then return that new array as result. The function only accepts the numpy array, otherwise raise error.
# def vertical_stack(*arrays):
    
#     arr12=np.vstack(arrays)
#     return arr12



# a=np.arange(12 ,dtype=int).reshape(3,4)
# b=np.arange(12,24).reshape(3,4)
# c=np.arange(24,36,dtype=float).reshape(3,4)

# print(vertical_stack(a,b,c))
 


 
 
 
 
 
# Q-13  Create a python function named date_array that accepts two dates as string format and returns a numpy array of dates between those 2 dates. The function only accept 2 strings, otherwise raise error. The date format should be like this only: 2022-12-6. The end date should be included and for simplicity, choose dates from a same year.
# 
#  
# from datetime import date 
# def date_array(start_date, end_date):
#     if not isinstance(start_date,end_date,str):
#         raise TypeError("Can hve only string")

#     else:
#         arr13=np.arange(np.datetime64(start_date),np.datetime64(end_date),dtype=date)
#         return arr13
    
    

# print(date_array( '2020-09-15', '2020-09-25')  )



# Q-14: Subtract the mean of each row from a matrix.  
    
# def  mean(arr14):
#     result=np.mean(arr14,axis=1,keepdims=True) 
#     return arr14-result    


# arr14=np.arange(15).reshape(3,5)

# print(mean(arr14)



# Q-15: Swap column-1 of array with column-2 in the array
# def swap(arr15):
#      arr15[:,[0,1]]= arr15[:,[1,0]]
#      return arr15


# arr15=np.arange(15).reshape(3,5)
# print(swap(arr15))



# Q-16 replace odd elements in arrays with -1.
# def replace(arr16):
#     for i in np.arange(0,3):
#         for j in np.arange(0,4):
#             if(arr16[i][j]%2!=0):
#               arr16[i][j]=-1
            
        
#     return arr16

# arr16=np.arange(12).reshape(3,4)

# print(replace(arr16))




# Q-17: Given two arrays of same shape make an array of max out of two arrays. (Numpy way)
# def maxout(a,b):
#     c=np.maximum(a,b)
#     return c
           
# a=np.random.randint(1,50,5)
# b=np.random.randint(1,50,5)
# print(a)
# print(b)

# print(maxout(a,b))





# # Q-18 Answer below asked questions on given array:
# Fetch Every alternate column of the array
# Normalise the given array
# https://en.wikipedia.org/wiki/Normalization_(statistics)

# There are different form of normalisation for this question use below formula.


# def normalized(arr17):
#     alternate=arr17[:,::2]
#     result=arr17-np.min(arr17)/np.max(arr17)-np.min(arr17)
#     return alternate,result




# arr17 = np.random.randint(low=1, high=10000, size=40).reshape(8,5)
# alternate, result = normalized(arr17)

# print("Alternate columns:")
# print(alternate)

# print("Normalized array:")
# print(result)




# Q-19: Write a function which will accept 2 arguments.
# First: A 1D numpy array arr

# Second: An integer n {Please make sure n<=len(arr)}

# Output: The output should be the nth largest item out of the array

# def fun(a,b):
#     s=np.sort(a)
#     return s[-b]




# arr=np.array([20,45,67,34,38,99])
# n=4

# print(fun(arr,n))



# Q-20: Create the following pattern without hardcoding. Use only numpy functions and the below input array a.


# a=np.array([1,2,3])

# b=np.repeat(a,3)
# c=np.tile(a,3)
# print(np.hstack((b,c)))



