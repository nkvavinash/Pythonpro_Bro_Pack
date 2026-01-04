#multiple inhertitance
class Animal:
    def __init__(self, name):  
        self.name = name

class Prey(Animal):
    def flee(self):
        print(f"{self.name} animal is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} animal is hunting") 
# Rabbit class inheriting from Prey class   
class Rabbit(Prey):
    pass

# Hawk class inheriting from Predator class    
class Hawk(Predator):
    pass        
# Lion class inheriting from both Prey and Predator classes    
class Lion(Prey, Predator):
    pass    
# Creating instances of Rabbit, Hawk, and Lion classes
rabbit = Rabbit("Thumper")
hawk = Hawk("Falcon")
lion = Lion("Simba")       
# Demonstrating the functionality
rabbit.flee()  # Inherited from Prey class
hawk.hunt()    # Inherited from Predator class
lion.flee()    # Inherited from Prey class
lion.hunt()    # Inherited from Predator class 


# Output:
# This animal is fleeing
# This animal is hunting
# This animal is fleeing
# This animal is hunting        