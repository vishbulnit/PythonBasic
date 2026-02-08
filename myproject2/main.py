
from mypackage2.insert_data import process_student_data

def run():
    std_id = int(input("enter student id: "))
    std_nam = input("enter student name: ")
    std_rol = int(input("enter student roll number: "))
    std_std = input("enter student standard: ")
    std_div = input("enter student division: ")
    std_add = input("enter student address: ")

    process = process_student_data()
    process.insert_data(std_id,std_nam,std_rol,std_std,std_div,std_add)

if __name__ == "__main__":
    run()


