#class variable = shared among all instances of a class
class Student:
    school_name = "ABC High School"  # class variable
    no_students = 0                   # class variable

    def __init__(self, name, age, grade):
        self.name = name          # instance variable
        self.age = age            # instance variable
        self.grade = grade        # instance variable
        Student.no_students += 1  # incrementing class variable

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}, School: {Student.school_name}")

# Creating instances of the Student class
student1 = Student("Alice", 14, "9th")
student2 = Student("Bob", 15, "10th")   
student3 = Student("Charlie", 13, "8th")
student4 = Student("Diana", 14, "9th")

print("Student Information:")
student1.display_info()
student2.display_info()
print(f"Accessing class variable directly: {Student.school_name}")

print(student1.name)  # Accessing instance variable
print(student2.age)   # Accessing instance variable

student1.grade = "10th"  # Modifying instance variable
print(f"After grade update, {student1.name}'s grade: {student1.grade}") 


print(student1.school_name)  # Accessing class variable via instance
print(Student.school_name)  # Accessing class variable via instance

print(f"Total number of students: {Student.no_students}")

print(f"My Graduating student from {student1.school_name} is total of {Student.no_students} students.")