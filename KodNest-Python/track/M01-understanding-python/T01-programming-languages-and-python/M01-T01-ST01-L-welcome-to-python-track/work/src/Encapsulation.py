# Private - __balance name mangling & getters and setters 
class Bank:
    def __init__(self):
        self.__balance = 30000 #private

    # getter 
    def get_balance(self):
        return self.__balance

    #setter
    def set_balance(self, amt):
        if amt > 0:
            self.__balance = amt
            print("The avilable balance is", self.__balance)

b = Bank()
# print(b.__balance)
print(b.get_balance)
print(b.set_balance(50000))
print(b.get_balance())
#name Mangling
print(b._Bank__balance)

# Procted Variables
class Employee:
    def __init__(self):
        self._salary = 10000

    def display(self):
        print(self._salary)

class Developer(Employee):
    def display(self):
        print(f"Developer salary: {self._salary}")

e = Employee()
e.display()
d = Developer()
d.display()

#public - balance, anyhwhere
class Student:
    def __init__(self):
        self.name = "Sai"
        self.password = 123

s = Student()
print(s.name)
print(s.password)




# Example of protected variable

class BankAccount:

    def __init__(self):
        self.__balance = 0

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        print("Current Balance:", self.__balance)


account = BankAccount()

account.deposit(5000)
account.withdraw(2000)
account.get_balance()
