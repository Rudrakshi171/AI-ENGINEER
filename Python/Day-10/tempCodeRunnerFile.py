
class Rectangle:

    def __init__(self,l,w):
        self.length=l
        self.width=w


    def perimeter(self):
        self.per= 2*(self.length + self.width)

    def area(self):
        self.area1= (self.length * self.width)

    def display(self):
        print(f"Length of rectangle is {self.length}")
        print(f"Width of rectangle is {self.width}")
        print(f"Perimeter of rectangle is {self.per}")
        print(f"Area of rectangle is {self.area1}")

obj1=Rectangle(3,4) 
obj1.perimeter()
obj1.area()
obj1.display() 