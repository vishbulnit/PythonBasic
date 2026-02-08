class cons:
    def __init__(self):
        print("constructor call....")
    def m1(self,x):
        print(x)
c=cons()
c1=cons()
c2=cons()
c3=cons()
print(id(c),id(cons))
print(id(c1),id(cons))
print(id(c2),id(cons))
print(id(c3),id(cons))
c.m1(10)
c.__init__()
c.__init__()
c.__init__()

class course:
    def __init__(self,id,name):
        self.id=id
        self.name=name
    def display(self):
        print("CourseID: ",self.id)
        print("CourseName: ",self.name)

course_list=[]
option = int(input("How many course you want to enter. [int]"))
for i in range(option):
    a = input("Enter the course ID: ")
    b = input("Enter the course name: ")
    co=course(a,b)
    course_list.append(co)

for cl in course_list:
    cl.display()






    





