
class student:
    def __init__(self, id, name, rollno, standard, division, address):
        self.id = id
        self.name = name
        self.rollno = rollno
        self.standard = standard
        self.division = division
        self.address = address

    def student_info(self):
        student_list= [self.id,self.name,self.rollno,self.standard,self.division,self.address]  
        return student_list

    