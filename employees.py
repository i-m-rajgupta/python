
class Employees:

    #COMPANY
    COMPANY = 'ABC'
    #Constructor
    def __init__(self,name,age,dept,salary):
        self.name = name
        self.age = age
        self.dept = dept
        self.salary = salary
        print("Constructor Called")

    def emp_info(self):
        print("Employee Name:",self.name)
        print("Employee Age:",self.age)
        print("Employee Dept:",self.dept)
        print("Employee Salary:",self.salary)

    def chamge_dept(self,new_dept):
        self.dept = new_dept
        print("Department changed to {}".format(new_dept))


