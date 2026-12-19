# Function Overloading
def add(a, b):
    print(a + b)

def add(a, b, c):
    print(a, b , c)

# add(10, 20) #30
add(10, 20, 30)

# Default arguments
def add(a = 0, b = 0, c = 0, d = 0):
    print(a + b + c + d)
print(add(10, 20, 30, 40)) 
print(add())
print(add(10, 20))

# * args 
def add(*number): 
    print(sum(number))
print(add(10, 20, 30, 40))
print(add())
print(add(10, 20))

# ** kwargs 
def add(**number):
    print(sum(number.values()))
print(add(a = 10, b = 20, c = 30, d = 40))
print(add())
print(add(a = 20, b = 10))

# Method overriding
class Payment:
    def payment_method(self):
        print("Payment metyhod is any method")
class Cash(Payment):
    def Payment_method(self):
        print("Payment method is cash")
class Cheque(Payment):
    def Payment_method(self):
        print("Payment method is cheque")
class Card(Payment):
   def payment_method(self):    
        print("Payment method is card")

cash = Cash()
cheque = Cheque()



