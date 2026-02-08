
class ParentClass:
    def __init__(self):
        pass
    def method(self):
        pass

class ChildClass(ParentClass):
    def additional_method(self):
        pass

# Defining the Parent Class
class Person:
    def __init__(self, name, id):
        self.name = name
        self.id = id
    def display_info(self):
        return f"Name: {self.name}, ID: {self.id}"
    def display_name(self):
        return f"Name: {self.name}"
    def display_id(self):
        return f"Name: {self.id}"
    
# Defining the Child Class
class Student(Person):
    def study(self):
        return f"{self.name} is studying."
    
# Creating and Testing Instances
student = Student("Samuel", 102)
print(student.display_info())  
print(student.study()) 
print(student.display_id())
print(student.display_name())

#############################################################
print("************************************")
class canfly:
    def __init__(self,name):
        print(f'{name} can fly.')
        self.m1()

    def m1(self):
        print("This is general information about flying.")    

class can_run(canfly):
    def __init__(self, name):
        print(f'{name} can run.')
        self.m2()
        super().__init__(name)

    def m2(self):
        print("This is general information about running.")


class can_stop(can_run):
    def __init__(self, name):
        print(f'{name} can stop.')
        self.m3()
        super().__init__(name)


    def m3(self):
        print("This is general information about stopping.")

a1 = can_stop("Aeroplane")

