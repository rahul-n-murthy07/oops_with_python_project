from utility import *
from employee import *


class EmployeesManager:
    def __init__(self):
        self.employees = []

    def add_employee(self):
        print('Enter employee data')
        name = input("Enter employee name")
        age = input_is_valid("Enter employee age: ")
        salary = input_is_valid("Enter employee salary: ")
        id = input_is_valid("enter the employee id :")
        self.employees.append(Employee(id , name, age, salary))

    def list_employee(self):
        if len(self.employees) == 0:
            print("\nEmployee list is empty !")
            return
        else:
            for emp in self.employees:
                print(emp)

    def delete_employees_with_age(self, age_from, age_to):
        self.employees = [emp for emp in self.employees  
                         if not (age_from <= emp.age <= age_to)]

    def delete_employees_with_id(self, id):
        self.employees = [emp for emp in self.employees  
                         if emp.id != id]

    def find_employee_by_name(self, name,id ):
        for emp in self.employees:
            if emp.name == name and emp.id == id:
                return emp
        return None

    def update_salary_by_name(self, name,id,  salary):
        emp = self.find_employee_by_name(name, id )
        if emp is None:
            print('Error: No employee found')
        else:
            emp.salary = salary