class Employee: 
    def __init__(self, name): 
        self.name = name 
 
    def role(self): 
        return 'Employee' 
 
class Developer(Employee): 
    def __init__(self, name, language): 
        super().__init__(name) 
        self.language = language 
 
    def role(self): 
        return f'{self.language} Developer' 
 
d = Developer('Priya', 'Python') 
print(d.name, d.role()) 
print(isinstance(d, Employee)) 

class Manager(Employee):
    def __init__(self, name):
        super().__init__(name)

    def role(self):
        return 'Manager'

class Tester(Employee):
    def __init__(self, name):
        super().__init__(name)

    def role(self):
        return 'Tester'