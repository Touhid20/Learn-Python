class Employee():
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def display_info(self):
        print("The name of employee: ", self.name)
        print("The name of employee id: ", self.emp_id)

class Manager(Employee):
    def display_department(self, dept_name):
        print("The name of department",dept_name)


class Developer(Manager):
    def display_expertise(self, lang_name):
        print("The name of department",lang_name)

manager = Manager('Touhid', 101)
devloper = Developer('Ashik', 102)

manager.display_info()
manager.display_department("Engineering")
devloper.display_info()
devloper.display_department("Engineering")
devloper.display_expertise("python")


