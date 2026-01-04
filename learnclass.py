#oops concept 

from car import Car

car1 = Car("Mustanf",2025,"Red",False)
car2= Car("BMW",2023,"Black",True)
car3= Car("Audi",2024,"White",True)


print(f"Car Model: {car1.model}")
print(f"Car Year: {car1.year}")
print(f"Car Color: {car1.color}")
print(f"Is Car for Sale: {car1.for_sale}")

print("*******************************")
print(f"Car Model: {car2.model}")
print(f"Car Year: {car2.year}")
print(f"Car Color: {car2.color}")          
print(f"Is Car for Sale: {car2.for_sale}")

print("*******************************")
print(f"Car Model: {car3.model}")
print(f"Car Year: {car3.year}")
print(f"Car Color: {car3.color}")          
print(f"Is Car for Sale: {car3.for_sale}")

car1.start()
car2.start()
car3.start()

car1.stop()
car2.stop()
car3.stop()

car1.describe()
car2.describe()
car3.describe()

        

