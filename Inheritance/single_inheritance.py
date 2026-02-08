
class Person:
    """Represents a general person with basic details."""
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def get_details(self):
        return f"Name: {self.name}, ID: {self.id}"

class Student(Person):
    """Represents a student, extending the Person class to include academic details."""
    def __init__(self, name, id, grade, courses):
        super().__init__(name, id)
        self.grade = grade
        self.courses = courses

    def get_details(self):
        return f"Name: {self.name}, ID: {self.id}, Grade: {self.grade}, Courses: {', '.join(self.courses)}"

# Example usage in a school system
student = Student("Samuel", 5678, "B+", ["Math", "Physics", "Computer Science"])
print(student.get_details())

####################################

class BankTransaction:
    def __init__(self, amount):
        self.amount = amount

    def process(self):
        if self.amount <= 100:
            print(f'Entered amount is less than $100') 
        elif self.amount <= 250:
            print(f'Entered amount is less than $250') 
        elif self.amount <= 500:
            print(f'Entered amount is less than $500')  
        else:
            print(f'Amount > 500')

        print(f'Processing payment of $ {self.amount}')  
    
        return True

class LoggedTransaction(BankTransaction):
    def process(self):
        success =  super().process()

        if success:
            if self.amount <= 1000:
                print(f'Entered amount is less than $1000') 
            elif self.amount <= 1500:
                print(f'Entered amount is less than $1500') 
            elif self.amount <= 2000:
                print(f'Entered amount is less than $2000')  
            else:
                print(f'Amount > 2000')  

        print(f'LOG: Transaction for $ {self.amount} was successful.')
        
        return success

tx = LoggedTransaction(700)
x = tx.process()
print(x)






