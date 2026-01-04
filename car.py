class Car:
    def __init__(self,model,year,color,for_sale):
        self.model= model
        self.year= year
        self.color= color
        self.for_sale= for_sale

    def start(self): 
        print(f"The {self.model} is starting.")

    def stop(self):
        print(f"The {self.model} is stopping.")

    def describe(self):
        sale_status = "for sale" if self.for_sale else "not for sale"
        print(f"{self.model} ({self.year}, {self.color}) is {sale_status}.")
