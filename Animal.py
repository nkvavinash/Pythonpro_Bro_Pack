#inheritence = Allowing a class to inherit attributes and methods from another class
#helps with code reusability and establishing a hierarchical relationship between classes.


class Animal:
    def __init__(self, species, age,is_alive):
        self.species = species
        self.age = age
        self.is_alive = is_alive

    def make_sound(self):
        print("Some generic animal sound")

    def eat(self):
        print(f"The {self.species} is eating.") 
    def sleep(self):
        print(f"The {self.species} is asleep.")   


# Dog class inheriting from Animal class    
class Dog(Animal):
    def __init__(self, name, breed, age, is_alive=True):
        super().__init__("Dog", age, is_alive)  # Calling the constructor of the parent class
        self.name = name
        self.breed = breed

    def make_sound(self):
        print("Woof Woof!")  # Overriding the make_sound method

    def fetch(self, item):
        print(f"{self.name} is fetching the {item}.")
    
    def eat(self):
        print(f"{self.name} the {self.breed} is eating dog food.")  # Overriding the eat method

   
# Cat class inheriting from Animal class    
class Cat(Animal):
    def __init__(self, name, color, age, is_alive=True):
        super().__init__("Cat", age, is_alive)  # Calling the constructor of the parent class
        self.name = name
        self.color = color

    def make_sound(self):
        print("Meow Meow!")  # Overriding the make_sound method

    def scratch(self):
        print(f"{self.name} is scratching the furniture.")
    
    def eat(self):
        print(f"{self.name} the {self.color} cat is eating cat food.")  # Overriding the eat method


# Creating instances of Dog and Cat classes
dog1 = Dog("Buddy", "Golden Retriever", 3)
cat1 = Cat("Whiskers", "Tabby", 2)  

# Demonstrating the functionality
dog1.make_sound()   
dog1.eat()
dog1.sleep()
dog1.fetch("ball")  
cat1.make_sound()  
cat1.eat()
cat1.sleep()        

