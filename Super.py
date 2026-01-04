#super() function example: which is used to call the parent class constructor or methods from a child class.

class Shape:
    def __init__(self,color,is_filled):
        self.color= color
        self.is_filled= is_filled

    def describe(self):
        fill_status = "filled" if self.is_filled else "not filled"
        print(f"A {self.color} shape that is {fill_status}.")   

class Circle(Shape):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius= radius
    def area(self):
        return 3.14 * self.radius * self.radius


class Square(Shape):
    def __init__(self,color,is_filled,side_length):
        super().__init__(color,is_filled)
        self.side_length= side_length   
    
    def area(self):
        return self.side_length * self.side_length

class Rectangle(Shape):
    def __init__(self,color,is_filled,length,width):
        super().__init__(color,is_filled)
        self.length= length
        self.width= width   

    def area(self):
        return self.length * self.width

class Triangle(Shape):
    def __init__(self,color,is_filled,base,height):
        super().__init__(color,is_filled)   
        self.base= base
        self.height= height   

    def area(self):
        return 0.5 * self.base * self.height
    


c1= Circle(color="red",is_filled=True,radius=7)
s1= Square(color="blue",is_filled=False,side_length=4)
r1= Rectangle(color="green",is_filled=True,length=5,width=3)     
t1= Triangle(color="yellow",is_filled=False,base=6,height=4)

print(c1.color)
print(f"Circle Area: {c1.area()}")
print(s1.color)
    
print(f"Square Area: {s1.area()}")         