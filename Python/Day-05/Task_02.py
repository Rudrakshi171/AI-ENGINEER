# Problem 1: Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:

# Salary(Lakhs) : Tax(%)



# before_salary=int(input("Enter your salary before deduction :  "))
# after_taxes=0

# if(before_salary>400000 and before_salary<800000):
#     after_taxes=0.05*before_salary
# elif(before_salary>=800000 and before_salary<1200000):
#     after_taxes=0.10*before_salary
# elif(before_salary>=1200000 and before_salary<1600000):
#     after_taxes=0.15*before_salary
# elif(before_salary>=1600000 and before_salary<2000000):
#     after_taxes=0.20*before_salary
# elif(before_salary>=2000000 and before_salary<2400000):
#     after_taxes=0.25*before_salary
# elif(before_salary>=2400000):
#     after_taxes=0.30*before_salary
# else:
#     after_taxes=0  
# hra=0.10*before_salary
# da=0.05*before_salary
# pf=0.03*before_salary
# after_salary=before_salary-(after_taxes + hra+da+pf)
# print(after_salary)


#problem 2 : Write a program that take a user input of three angles and will find out whether it can form a triangle or not.

# a1=int(input("Enter the first angle : "))
# a2=int(input("Enter the second angle : "))
# a3=int(input("Enter the third angle : "))
# sum=a1+a2+a3

# if(sum==180 and a1>0 and a2>0 and a3>0 ) :
#     print("It can form triangle")
# else:
#     print("It can not formed triangle")    


# Problem 5 - Exercise 12: Display Fibonacci series up to 10 terms.
# Note: The Fibonacci Sequence is a series of numbers. The next number is found by adding up the two numbers before it. The first two numbers are 0 and 1. For example, 0, 1, 1, 2, 3, 5, 8, 13, 21. The next number in this series above is 13+21 = 34

# first=0
# second=1
# print(first)
# print(second)

# for i in range(0,8):
#     temp=second
#     second=first
#     first=temp+second
#     print(first)


# Problem 6 - Find the factorial of a given number.
# Write a program to use the loop to find the factorial of a given number.

# The factorial (symbol: !) means to multiply all whole numbers from the chosen number down to 1.


# num=int(input("enter the number"))

# factorial=1
# for i in  range(num,0,-1):
#     factorial*=i
# print(factorial)    




# Problem 7 - Reverse a given integer number.
# num=int(input("enter the number"))
# reversed_no=0
# temp=num
# while(num>0):
#     rem=num%10
#     reversed_no=reversed_no*10+rem
#     num=num//10

# print(reversed_no)    


# Problem 10: Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number. The numbers obtained should be printed in a space-separated sequence on a single line.


# num=int(input("enter the number"))
# for i in range(1000,3001):
#     num=i
#     flag=True
#     while(num>0):
#         temp=num%10
        
#         if(temp%2!=0):
#             flag=False
#             break

#         num=num//10
     

# if(flag):
#     print(i,end=" ")          
# else:
#     print("error")