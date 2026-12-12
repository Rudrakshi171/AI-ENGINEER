import mysql.connector
class DBhelper:

    def __init__(self,db):

        try:
            self.conn=mysql.connector.connect(host='localhost',username='root',password='',database=db)
            self.mycursor=self.conn.cursor()


        
            print("Connected to Database")


        except mysql.connector.Error as e:
            print("Database connection error:", e)



        

    
    def register(self,name,email,passward):
        try:

           self.mycursor.execute("""INSERT INTO `users` (`name`, `email`, `passward`) VALUES (%s, %s, %s)""", (name, email, passward))
           self.conn.commit()
           

        except mysql.connector.Error as e:
            print("Error occurred while registering user:", e)  
            return -1

        else:
            return 1 



    def search(self,email,passward):
        

        self.mycursor.execute(""" SELECT * FROM users
            WHERE email LIKE '{}' AND passward LIKE '{}'""".format(email, passward) )


        data=self.mycursor.fetchall()

        return data


        
                     

