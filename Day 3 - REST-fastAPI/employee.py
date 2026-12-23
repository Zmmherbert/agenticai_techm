from enum import Enum

class Designation(Enum):
    DEVELOPER = "Developer"
    HR = "HR"
    ACCOUNTS = "Accounts"

class Employee:
    def __init__(self, empno=0, name="", designation=Designation.DEVELOPER, salary=0.0, deptno=0, is_permanent=True, leave_days_available=0):
        self.empno = empno
        self.name = name
        self.designation = designation
        self.salary = salary
        self.deptno = deptno
        self.is_permanent = is_permanent
        self.leave_days_available = leave_days_available

    @property
    def designation(self):
        return self._designation

    @designation.setter
    def designation(self, value):
        if not isinstance(value, Designation):
            raise ValueError(f"Invalid designation '{value}'. Must be an instance of Designation Enum")
        self._designation = value

    def apply_leave(self, days):
        if self.designation == Designation.DEVELOPER and days <= 5 and days <= self.leave_days_available and self.is_permanent:
            self.leave_days_available -= days
            return True
        elif self.designation == Designation.HR and days <= 3 and days <= self.leave_days_available and self.is_permanent:
            self.leave_days_available -= days
            return True
        elif self.designation == Designation.ACCOUNTS and days <= 8 and days <= self.leave_days_available and self.is_permanent:
            self.leave_days_available -= days
            return True
        return False

    def give_raise(self, amount):
        if amount > 0:
            self.salary += amount
            return True
        return False

employee1 = Employee(1, "Zander Herbert", Designation.DEVELOPER, 60000.0, 1, True, 10)

# employee1.apply_leave(5)
# print(employee1.leave_days_available)
# employee1.give_raise(5000.0)
# print(employee1.salary)