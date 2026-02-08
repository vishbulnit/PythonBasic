
class Person:
  def __init__(self, name, surname='Vishwakarma', a=10, b=15):
    self.name = name
    self.surname = surname
    self.a = a
    self.b = b

  def greet(self):
    return "Hello, " + self.name + " " + self.surname

  def welcome(self):
    message = self.greet()
    print(message + "! Welcome to our website.")
    
  def add(self):
    return self.a + self.b

  def display_add(self):
    c = self.add()   
    print("addition: " + str(c)) 

#p1 = Person("Tobias")
#p1.welcome()
#p1.display_add()

############################

class collage:
  collage_name = "Bhartiya Vidya Mandir"
  collage_address = "Worli Naka"
  collage_medium = "Hindi/Marathi"

  def __init__(self, stu_rollno, stu_name, stu_section):
    self.stu_rollno = stu_rollno
    self.stu_name = stu_name
    self.stu_section = stu_section

  def display_stu_info(self):
    print(f"rollnumber: {self.stu_rollno} name: {self.stu_name} section: {self.stu_section}")

  def local_variable(self):
    abc = 100
"""
s1 = collage(101, "VISHNU", "D")
s2 = collage(102, "NITYA", "A")
s3 = collage(103, "SHIVAAY", "C")
s4 = collage(104, "BULBUL", "B")
s5 = collage(105, "SURYA", "E")

print("*********************")
print(s1.collage_name, s1.collage_medium, s1.collage_address,s1.display_stu_info())
print("*********************")
print(s2.collage_name, s2.collage_medium, s2.collage_address,s2.display_stu_info())
print("*********************")
print(s3.collage_name, s3.collage_medium, s3.collage_address,s3.display_stu_info())
print("*********************")
print(s4.collage_name, s4.collage_medium, s4.collage_address,s4.display_stu_info())
print("*********************")
print(s5.collage_name, s5.collage_medium, s5.collage_address,s5.display_stu_info())
print("*********************")
"""
#####################################

class Student:
    # Class-level attribute (shared by all students)
    school_name = "Global Academy"

    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age

    # 1. Purpose: Accessing/Modifying shared class state
    
    @classmethod
    def present_school(cls):
        print(cls.school_name)
    
    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name

    # 2. Purpose: Factory Method (Alternative Constructor)
    @classmethod
    def from_birth_year(cls, name, birth_year):
        import datetime
        age = datetime.date.today().year - birth_year
        return cls(name, age)  # Creates a new Student instance

# Usage
# Call directly on the class
Student.present_school()
Student.change_school("International High")
Student.present_school()

# Use a factory method to create an object
s1 = Student.from_birth_year("Vishnukumar", 1991)
print(f"{s1.name} is {s1.age} years old at {s1.school_name}.")

s2 = Student.from_birth_year("Surya", 1997)
print(f"{s2.name} is {s2.age} years old at {s2.school_name}.")

s3 = Student.from_birth_year("Jagdeep", 1989)
print(f"{s3.name} is {s3.age} years old at {s3.school_name}.")