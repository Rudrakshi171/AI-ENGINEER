import numpy as np

a=np.random.randint(1,100,15)


b=np.random.randint(1,100,24).reshape(6,4)


# sorting the array in ascending order using sort() function

# print(np.sort(a))

# print(np.sort(b,axis=0)) # sorting the array along the columns


# np.append() function is used to append values to the end of an array. It takes two arguments, the first is the array to which we want to append values, and the second is the values we want to append.

# print(np.append(a,100)) # appending a single value to the end of the array


# print(np.append(b,np.ones((6,1),dtype=int),axis=1)) # appending a column of ones to the end of the array






# np.concatenate() function is used to join two or more arrays along an existing axis. It takes a tuple of arrays as the first argument, and the axis along which to join the arrays as the second argument.


c=np.arange(6).reshape(2,3)
d=np.arange(6,12).reshape(2,3)

print(np.concatenate((c,d),axis=0)) # joining the arrays along the rows

print(np.concatenate((c,d),axis=1)) # joining the arrays along the columns  



# np.unique() function is used to find the unique elements in an array.
e=np.array([1,2,2,3,3,4])
print(np.unique(e))



# np.expand_dims is used to add new axes to an array.

print(np.expand_dims(c,axis=0)) # adding a new axis at the beginning of the array


# np.where() function is used to return the indices of the elements in an array that satisfy a given condition. It takes a condition as the first argument, and returns a tuple of arrays, one for each dimension of the input array, containing the indices of the elements that satisfy the condition.

print(np.where(a>50)) # returning the indices of the elements which are greater than 50

print(np.where(a>50,0,a))

# np.argmax() function is used to return the indices of the maximum values along an axis. It takes an array as the first argument, and the axis along which to find the maximum values as the second argument.


print(np.argmax(a)) # returning the indices of the maximum values along the columns

# np.argmin() function is used to return the indices of the minimum values along an axis. It takes an array as the first argument, and the axis along which to find the minimum values as the second argument.


print(np.argmin(a)) # returning the indices of the minimum values along the columns


# np.cumsum function is used to return the cumulative sum of the elements along a given axis. It takes an array as the first argument, and the axis along which to find the cumulative sum as the second argument.


print(np.cumsum(a)) # returning the cumulative sum of the elements along the columns

print(b)
print(np.cumsum(b,axis=0)) # returning the cumulative sum of the elements along the rows

print(np.cumprod(a))
print(np.cumprod(b,axis=1)) # returning the cumulative product of the elements along the columns


# np.percentile() function is used to return the qth percentile of the elements along a given axis. It takes an array as the first argument, and the qth percentile as the second argument.

print(np.percentile(a,90))


# np.histogram function is used to compute the histogram of a set of data. It takes an array as the first argument, and the number of bins as the second argument.

print(np.histogram(a, bins=[0,20,40,60,80,100])) # returning the histogram of the elements along the columns




# np.corrcoef() function is used to compute the correlation coefficient of two arrays. It takes two arrays as the first and second arguments, and returns the correlation coefficient of the two arrays.


print(np.corrcoef(c,d))


# np.isin  function if used to check if the elements of an array are present in another array. It takes two arrays as the first and second arguments, and returns a boolean array indicating whether each element of the first array is present in the second array.

print(np.isin(c,d)) # checking if the elements of the first array are present in the second array


