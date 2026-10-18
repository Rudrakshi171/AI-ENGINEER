# Q-1: Rectangle Class
# Write a Rectangle class in Python language, allowing you to build a rectangle with length and width attributes.

# Create a Perimeter() method to calculate the perimeter of the rectangle and a Area() method to calculate the area of ​​the rectangle.

# Create a method display() that display the length, width, perimeter and area of an object created using an instantiation on rectangle class.


# class Rectangle:

#     def __init__(self,l,w):
#         self.length=l
#         self.width=w


#     def perimeter(self):
#         self.per= 2*(self.length + self.width)

#     def area(self):
#         self.area1= (self.length * self.width)

#     def display(self):
#         print(f"Length of rectangle is {self.length}")
#         print(f"Width of rectangle is {self.width}")
#         print(f"Perimeter of rectangle is {self.per}")
#         print(f"Area of rectangle is {self.area1}")

# obj1=Rectangle(3,4) 
# obj1.perimeter()
# obj1.area()
# obj1.display()       



# Q-2: Bank Class
# Create a Python class called BankAccount which represents a bank account, having as attributes: accountNumber (numeric type), name (name of the account owner as string type), balance.
# Create a constructor with parameters: accountNumber, name, balance.
# Create a Deposit() method which manages the deposit actions.
# Create a Withdrawal() method which manages withdrawals actions.
# Create an bankFees() method to apply the bank fees with a percentage of 5% of the balance account.
# Create a display() method to display account details. Give the complete code for the BankAccount class.
# Eg. After making above classes and methods, on executing below code:-

# newAccount = BankAccount(2178514584, "Mandy" , 2800)

# newAccount.Withdrawal(700)

# newAccount.Deposit(1000)

# newAccount.display()
# Output:

# Account Number :  2178514584
# Account Name :  Mandy
# Account Balance :  3100 ₹

# class BankAccount:


#     def __init__(self,accountnumber,name,balance):
#         self.a_no=accountnumber
#         self.names=name
#         self.balances=balance


#     def Deposit(self,d_amount):

#         self.balances+=d_amount
        


#     def Withdrawal(self,w_amount):

#          if w_amount <= self.balances:
#             self.balances -= w_amount
#          else:
#             print("Insufficient balance")




#     def bankfees(self):
#         self.balances*=0.95


#     def display(self):
#         print(f"Account Number : {self.a_no}") 
#         print(f"Account Name : {self.names}")     
#         print(f"Account Balances : {self.balances}")


   




# name=input("Enter account holder name : ")
# a_no=int(input("Enter Account number : "))
# balance=int(input("Enter the balance : "))

# obj1=BankAccount(a_no,name,balance)
# obj1.Withdrawal(700)
# obj1.Deposit(1000)
# obj1.display()


# Q-3:Computation class
# Create a Computation class with a default constructor (without parameters) allowing to perform various calculations on integers numbers.

# Create a method called Factorial() which allows to calculate the factorial of an integer n. Integer n as parameter for this method

# Create a method called naturalSum() allowing to calculate the sum of the first n integers 1 + 2 + 3 + .. + n. Integer n as parameter for this method.

# Create a method called testPrime() in the Calculation class to test the primality of a given integer n, n is Prime or Not? Integer n as parameter for this method.

# Create a method called testPrims() allowing to test if two numbers are prime between them. Two integers are prime to one another if they have only 1 as their common divisor. Eg. 4 and 9 are prime to each other.

# Create a tableMult() method which creates and displays the multiplication table of a given integer. Then create an allTablesMult() method to display all the integer multiplication tables 1, 2, 3, ..., 9.

# Create a static listDiv() method that gets all the divisors of a given integer on new list called Ldiv. 





# class Computation:

#     def __init__(self):
#         input1=int(input("""Enter the operation you want to Perform:                               
#           1. For calculating factorial of an integer     
#           2. For calculating the sum of first n integers  
#           3. For testing the integer is prime or not     
#           4. For testing if two numbers are prime between them                                            
#           5. For calculating multiplication of a number   
#           6. For getting all the divisors of a given integer """))

#         if(input1==1):

#             n1=int(input("Enter the number you want to calculate Factorial : "))

#             self.Factorial(n1)


#         elif(input1==2):


#             n2=int(input("Enter the number till you want to calculate sum of integers : "))

#             self.naturalSum(n2)




#         elif(input1==3):

#             n3=int(input("Enter the number you want to check :  "))

#             self.testPrime(n3)




#         elif(input1==4):

#             x=int(input("Enter the first number : "))
#             y=int(input("Enter the second number : "))

#             self.testPrims(x,y)



#         elif(input1==5):
#             j=int(input("Enter the number to print its table :"))

#             self.tableMult(j)
#             self.allTablesMult()




#         elif(input1==6):
#             n=int(input("Enter the number : "))
#             self.listDiv(n)



#     def Factorial(self,n1):
#         if(n1==0 or n1==1):
#             print("1")

#         elif(n1>1):
#             fact=n1
#             while(n1>1):
                 
#                 fact*=(n1-1) 
#                 n1=n1-1

#             print(fact)  

#         else:
#             print("You write invalid number")         



#     def naturalSum(self,n2):

#         sum=0
#         for i in range(n2,0,-1):
#             sum+=i

#         print(sum)    

#     def testPrime(self,n3):

#         count=0

#         for i in range(1,n3+1):

#             if(n3%i==0):
#                 count+=1

#         if(count==2):
#             print(f"{n3} is prime number")

#         else:
#             print(f"{n3} is not prime number ")


#     def testPrims(self,x,y):
#         flag=True
#         for i in range(2,min(x,y)+1):
#             if(x%i==0 and y%i==0 ):
#                 flag=False

#         if(flag):
#             print("Are prime to each other ")        


#         else:
#             print("Are not prime to each other ")

              
#     def tableMult(self,j):

#         for i in range(1,11):
#             print(f"{j} * {i} = {j*i}") 


#     def allTablesMult(self):
#         for i in range(1,10):
#             for k in range(1,11):
#                 print(f"{i} * {k} = {k*i}")


#     def listDiv(self,n):
#         l=[]
#         for i in range(1,n+1):
#             if(n%i==0):
#                 l.append(i)  

#         print(l)                 
# obj1=Computation()

# Q-4: Build flashcard using class in Python.
# Build a flashcard using class in python. A flashcard is a card having information on both sides, which can be used as an aid in memoization. Flashcards usually have a question on one side and an answer on the other.

# Example 1:

# Approach:

# Create a class named FlashCard.
# Initialize dictionary fruits using init() method. Here you have to define fruit name as key and it's color as value. E.g., {"Banana": "yellow", "Strawberries": "pink"}
# Now randomly choose a pair from fruits by using random module and store the key in variable fruit and value in variable color.
# Now prompt the user to answer the color of the randomly chosen fruit.
# If correct print correct else print wrong.
# Output:

# welcome to fruit quiz
# What is the color of Strawberries
# pink
# Correct answer
# Enter 0, if you want to play again: 0
# What is the color of watermelon
# green
# Correct answer
# Enter 0, if you want to play again: 1
# import random
# class FlashCard:

#     def __init__(self):
#         self.fruits={"Banana": "yellow", "Strawberries": "pink","apple":"red","orange":"orange","papaya":"yellowish","guava":"greenish"}
        

#         self.quiz()

#         i=int(input("Enter 0, if you want to play again:"))

#         while(i==0):
#             self.quiz()
#             i=int(input("Enter 0, if you want to play again:"))


#     def quiz(self):
#         self.fruit,self.color=random.choice(list(self.fruits.items()))
#         print("Welcome To Fruit Quiz")
#         a1=input(f"What is the color of {self.fruit} :")
#         if(a1.lower()==self.color.lower()):
#             print("Correct Answer")

#         else:
#             print("Wrong Answer")    






# obj1=FlashCard()




