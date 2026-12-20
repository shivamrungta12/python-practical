# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<10}{self.department:<12}"
              f"{type(self).__name__:<20}{self.calculate_salary():>12.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = 0.20 * self.base_salary
        da = 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance  # fraction from 0 to 1

    def calculate_salary(self):
        return self.base_salary * self.attendance

    def display_info(self):
        super().display_info()
        print(f"      (attendance {self.attendance:.0%})")


staff = [
    FullTimeEmployee("E101", "Asha", "CSE", 60000, 5000),
    FullTimeEmployee("E102", "Ravi", "Physics", 55000),
    PartTimeEmployee("E201", "Meena", "Maths", 600, 48),
    PartTimeEmployee("E202", "John", "English", 500, 40),
    Intern("I301", "Kiran", "CSE", 15000, 0.9),
]

print("MONTHLY PAYROLL REPORT".center(60))
print("=" * 60)
print(f"{'ID':<6}{'Name':<10}{'Department':<12}{'Type':<20}{'Salary':>12}")
print("-" * 60)
for employee in staff:
    employee.display_info()  # polymorphic call
print("-" * 60)
print(f"{'Total expenditure':<48}{sum(e.calculate_salary() for e in staff):>12.2f}")
