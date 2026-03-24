
class Employee:
    def __init__(self, id, name, age, salary):
        self.id = id
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
        return f'Employee {self.name} : {self.id} has age {self.age} and salary {self.salary}'

    def __repr__(self):
        return f'Employee(name={self.name}, id={self.id}, age={self.age}, salary={self.salary})'