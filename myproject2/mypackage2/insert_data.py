
from mypackage2.student_class import student

path = r"D:\Vishnu_Practice\PythonBasic\myproject2\mypackage2\student_data.txt"

class process_student_data:

    def insert_data(self,id, name, rollno, standard, division, address):
        s1 = student(id, name, rollno, standard, division, address)
        result = (s1.student_info())
        with open(path, "a") as file:
            file.write("\n")
            for item in result:
                file.writelines(str(item) + " ")

