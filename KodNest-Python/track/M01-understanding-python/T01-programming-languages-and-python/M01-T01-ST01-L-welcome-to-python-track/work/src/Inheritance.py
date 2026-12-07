
# Parent Class
class Employee:
    def __init__(self, empname, empage, empsalary, emprole):
        self.empname = empname
        self.empage = empage
        self.empsalary = empsalary
        self.emprole = emprole

    # Inherited method
    def displayinfo(self):
        print(f"Name: {self.empname}")
        print(f"Age: {self.empage}")
        print(f"Salary: {self.empsalary}")
        print(f"Role: {self.emprole}")

    # Method to be overridden
    def work(self):
        print("Employee is working")


# Child Class - Developer
class Developer(Employee):
    # Overriding method
    def work(self):
        print("Development Work")

    # Specialized method
    def salary(self, amt):
        print(f"Developer is developing project: {amt}")


# Child Class - Tester
class Tester(Employee):
    # Overriding method
    def work(self):
        print("Testing Work")

    # Specialized method
    def salary(self, amt):
        print(f"Tester is testing project: {amt}")


dev = Developer("Alice", 25, 50000, "Developer")
test = Tester("Bob", 27, 45000, "Tester")

print("---- Developer ----")
dev.displayinfo()       # inherited
dev.work()              # overridden
dev.salary(50000)       # specialized

print("\n---- Tester ----")
test.displayinfo()      # inherited
test.work()             # overridden
test.salary(45000)      # specialized

