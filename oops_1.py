class test:
    def __init__(self):
        self.a=10
        self.b=20
        self.c=30
    def display(self):
        print(self.a)
        print(self.b)
        print(self.c)

class student:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
    def display(self):
        print(self.name)
        print(self.rollno)
        print(self.marks)

t=test()
t.display()

for i in range(5):
    nm=input("Enter Name: ")
    rl=input("Enter rollno: ")
    mr=input("Enter marks: ")
    s=student(nm,rl,mr)
    s.display()

