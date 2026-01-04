print("********* Welcome to Shoping Mall ************")

item= (input("Enter the number of items you want to buy: "))
price_per_item= float(input("Enter the price per item: "))      
quantity= int(input("Enter the quantity of each item: "))

total_cost= price_per_item * quantity

print("***********************************************")
print("************ Shopping Cart Summary ************")
print(f"Number of items: {item}")
print(f"Price per item: ${price_per_item:.2f}")
print(f"Quantity of each item: {quantity}") 

print(f"The total cost of your shopping cart is: ${total_cost:.2f}")

