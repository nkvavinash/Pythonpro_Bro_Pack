# this is new Project to learn python
print("Hello I am satrting new Project Today")

# Variables in python
# this are String , strings are serries of characters
first_var= "Avinash"
food= "Pizza"
email= "abc@gmail.com"  

print(f"Hello {first_var}")
print(f"I like to eat {food}")
print(f"My email is {email}")

# Integer variables
age= 22
year= 2024  
print(f"My age is {age}")
print(f"This year is {year}")
print(f"You are {age} years old in {year}")

#float variables
gpa= 73.4

print(f"Your gpa is {gpa}")

#boolean variables
is_happy= 1
is_sad= False   
print(f"Are you happy? {is_happy}")
print(f"Are you sad? {is_sad}") 
print(f"Are you happy? {is_happy}, Are you sad? {is_sad}")  
print("This is my first python project")

if is_happy:
    print("I am happy today!")
else:
    print("I am not happy today.")



name= "Avinash verma"
age = 32
is_student = True
height = 5.9    

print(type(name))        # Output: <class 'str'>
print(type(age))         # Output: <class 'int'>
print(type(is_student))  # Output: <class 'bool'>           
print(type(height))      # Output: <class 'float'>

print(int(height))

print(float(age))

print(str(age))


print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")

# Multiple assignment

input_name = input("Enter your name: ")
input_age = int(input("Enter your age: "))
input_height = float(input("Enter your height in feet: "))
input_is_student = input("Are you a student? (yes/no): ").strip().lower() == 'yes'  

print(f"Name: {input_name}")
print(f"Age: {input_age}")
print(f"Height: {input_height} feet")
print(f"Is Student: {input_is_student}")


input_age += 1
print(f"Next year, you will be {input_age} years old.")





