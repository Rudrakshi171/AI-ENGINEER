# Problem 1 - Print the following pattern. Write a program to use for loop to print the following reverse number pattern.
# 5 4 3 2 1 
# 4 3 2 1 
# 3 2 1 
# 2 1 
# 1


# for i in range(5,0,-1):
#     for j in range(i,0,-1):
#         print(j,end="")
#     print()   
# 



# Problem 2: Print the following pattern.
# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# * * * * 
# * * * 
# * * 
# * 

# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()  
# for i in range(4,0,-1):
#     for j in range(i,0,-1):
#         print("*",end=" ")
#     print()      


# Problem 3:Write a program to pring the following pattern
#     *
#   * * *
# * * * * *


# for i in range(1,4):
#     for j in range(3-i):
#         print(" ",end="")
    

#     for k in range(2*i-1):
#         print("*",end="")
#     print()    
        

# Problem 4:Write a program to print the following pattern
# 1

# 2 1

# 3 2 1

# 4 3 2 1

# 5 4 3 2 1     
   
# for i in range(1,6):
#     for j in range(i,0,-1):
#         print(j,end="")
#     print()       
        
# Problem 5: Write a Python Program to Find the Sum of the Series till the nth term:
# 1 + x^2/2 + x^3/3 + … x^n/n
# n will be provided by the user


# n=int(input("Enter the value of n : "))
# sum=1
# x=int(input("Enter the value of x : "))
# for i in range(2,n+1):
#     sum+=x**i/i
# print("The sum of the series is : ",sum)

# Problem 6: The natural logarithm can be approximated by the following series.


# If x is input through the keyboard, write a program to calculate the sum of the first seven terms of this series.

# x=int(input("Enter the value of x : "))

# sum=(x-1)/x


# for i in range(2,8):
#     sum+=((x-1)/x)**i/2

# print("The sum of the series is : ",sum)

# Problem 7 - Find the sum of the series upto n terms.
# Write a program to calculate the sum of series up to n term. For example, if n =5 the series will become 2 + 22 + 222 + 2222 + 22222 = 24690. Take the user input and then calculate. And the output style should match which is given in the example.


# n=int(input("Enter the value of n : "))
# sum=0
# for i in range(1,n+1):
#     sum+=int("2"*i)
# print("The sum of the series is : ",sum)




# Problem 8: Write a program to print all the unique combinations of 1,2,3 and 4
# Output:

# 1 2 3 4
# 1 2 4 3
# 1 3 2 4
# 1 3 4 2
# 1 4 2 3
# 1 4 3 2
# 2 1 3 4
# 2 1 4 3
# 2 3 1 4
# 2 3 4 1
# 2 4 1 3
# .
# .
# and so on


# for i in range(1, 5):

#     for j in range(1, 5):

#         for k in range(1, 5):

#             for l in range(1, 5):

#                 if i != j and i != k and i != l and j != k and j != l and k != l:
#                     print(i, j, k, l)


# n=int(input("Enter the value of n : "))
# str1=""
# while n>0:
#     if n%2==0:
#         str1+="0"

#     else:
#         str1+="1"
#     n//=2
# str1=str1[::-1]
# print("The binary representation is : ",str1)

