import sys

from dbhelper import DBhelper
class  Flipkart:

    def __init__(self):
        self.db = DBhelper("hit.db-demo")
        self.menu()


    def menu(self):

        self.user_input=input(""" 

        1. Enter 1 to register
        2. Enter 2 to login
        3. Anything else to leave
        """)


        if(self.user_input=='1'):
            self.register()


        
        
        elif(self.user_input=='2'):
            self.login()

        else:
            print("Thank you for visiting us")
            sys.exit(1000)    


    def register(self):
        name=input("Enter your name: ")
        email=input("Enter your email: ")
        passward=input("Enter your passward: ")

        result=self.db.register(name,email,passward)

        if(result):
            print("You have been registered successfully")
        else:
            print("Some error occured while registering you")

        self.menu()    





    def login(self):
        email=input("Enter your email :")
        passward=input("Enter your passward :")

        result=self.db.search(email,passward) 

        if len(result)==0:
            print("Invalid email or passward")
            self.login()
        else:
            print("Hello ",result[0][1],"You have been logged in successfully")

        self.menu() 



obj1=Flipkart()
