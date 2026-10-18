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

# Problem 9: Write a program that will take a decimal number as input and prints out the binary equivalent of the number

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


# Problem 10: Write a program that will take 2 numbers as input and prints the LCM and HCF of those 2 numbers

# a=int(input("Enter the first number : "))
# b=int(input("Enter the second number : "))
# lcm=1
# hcf=1
# for i in range(2,min(a,b)+1):
   
#    while a%i==0 and b%i==0 :
#        hcf*=i
#        a=a//i
#        b=b//i


# lcm=(a*b*hcf)    
            

# print("The LCM of the two numbers is : ",lcm)
# print("The HCF of the two numbers is : ",hcf)


# Problem 11: Create Short Form from initial character
# Given a string create short form ofthe string from Initial character. Short form should be capitalised.
# str1=input("Enter the string : ")
# str2=str1[0]
# for i in range(0,len(str1)):
#     if str1[i]==" ":
#         str2+=str1[i+1]
    
# str3=str2.upper()
# print(str3)        
        
# Problem 12: Append second string in the middle of first string
# Input:

# campusx
# data
# Output:

# camdatapusx


# str1=input("Enter first string : ")
# str2=input("Enter second string : ")

# str3=""
# a=len(str1)
# b=len(str2)
# length=a+b
# check=b

# for i in range(0,length):
#     if(i<a//2):
#         str3+=str1[i]

#     elif i>=(a//2) and check>0:
#         str3+=str2[b-check]
#         check-=1

#     else:
#         str3+=str1[(a//2):a+1]
#         break 
      
# print(str3)        

# Problem 14:Take a alphanumeric string input and print the sum and average of the digits that appear in the string, ignoring all other characters.

# str1=input("Enter the alphanumeric string : ")
# sum=0
# count=0
# for i in str1:
#     if(i.isdigit()==True):
#         count+=1
#         sum+=int(i)

# print(f"The sum of all the digit are {sum}")
# if(count>0):
#     print(f"The average of all digit are {sum/count}")
# else:
#     print("String does not hve any digit")    


# Problem 15: Removal of all characters from a string except integers.

# str1=input("Enter the alphanumeric string : ")
# str2=''
# for i in str1:
#    if i.isdigit():
#       str2+=i
# print(f"String after Removal of all characters from a string except integers are {str2}")


# Statement: Given a string. the task is to check if the string is symmetrical or not. A string is said to be symmetrical if both the halves of the string are the same.

# str1=input("Enter the string : ")
# flag=True
# j=len(str1)//2
# for i in range(0,j):
#     if(str1[i]!=str1[j+i]):
#         flag=False
# if(flag):
#     print("THe entered string is symmetrical")        
        
# else:
#     print("The entered string is not symmetrical")


#  Problem 17 : Reverse words in a given String
# Statement: We are given a string and we need to reverse words of a given string

str1=input("Enter the string : ")
