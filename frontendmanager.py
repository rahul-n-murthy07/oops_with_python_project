from utility import *
from EmployeesManager import *


class FrontendManager:
    def __init__(self):
        self.employeesManager = EmployeesManager()  

    def print_menu(self):
        print("\nprogram options: ")
        messages = [
            '0) Delete employee by id',
            '1) Add a new employee',
            '2) List all employees',
            '3) Delete by age range',
            '4) Update salary given a name',
            '5) End the program'
        ]
        print('\n'.join(messages))
        msg = f'Enter your choice ( from 0 to {len(messages) - 1}): '
        return input_is_valid(msg, 0, len(messages) - 1)

    def run(self):
        while True:
            choice = self.print_menu()

            if choice == 0:
                id = int(input("Enter employee id to delete: \n"))
                self.employeesManager.delete_employees_with_id(id)  
            elif choice == 1:
                self.employeesManager.add_employee()                
            elif choice == 2:
                self.employeesManager.list_employee()               
            elif choice == 3:
                age_from = int(input("Enter age from: \n"))
                age_to = int(input("Enter age to: "))
                self.employeesManager.delete_employees_with_age(age_from, age_to)  
            elif choice == 4:
                name = input("Enter employee name: \n")
                id = int(input("Enter employee id: \n"))       
                salary = int(input("Enter employee salary: \n"))
                self.employeesManager.update_salary_by_name(name, id, salary)  
            else:
                break