# Recursion : It is a Technique where the function you hve written call itself.

# Perform multiplication of two number without using *.

# Using Iteration


# def multiplication(a,b):
#     sum=0
#     for i in range(b):
#         sum=sum+a
#     return sum

    

# print("Multiplication of 7 and 8 is : ",multiplication(7,8))


# Using Recursion

# def multiplication(a,b):
    
#     if b==1:
#         return a
#     else:
#         return a+multiplication(a,b-1)

# print(multiplication(5,7))    


# Example 2 
# def fact(n):
#     if( n==1):
#         return 1
#     else:
#         return n*fact(n-1)

# print(fact(6))    


# Example 3
# def pailindrome(s1):
#     if(len(s1)<=1):
#         return "String is pailindrome"

#     else:
#         if s1[0]==s1[-1]:
#             pailindrome(s1[1:-1])
#         else:
#             print("It is not pailindrome")



# print(pailindrome('madam'))

# Example 13 : rabbit problem but by this its taking to much time .
# def rabbit_reproduce(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return rabbit_reproduce(n-1)+ rabbit_reproduce(n-2)


# print(rabbit_reproduce(12))

# we will do it by momiezation.

def memo(m,d):

    if m in d:
        return d[m]

    else:
        d[m]=memo(m-1,d)+memo(m-2,d)
        return d[m]

d={0:1,1:1}
print(memo(48,d))    

 
