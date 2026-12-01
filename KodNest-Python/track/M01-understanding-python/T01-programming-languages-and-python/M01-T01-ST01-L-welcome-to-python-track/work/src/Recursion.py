# Q-1: print numbers from 1 t0 5
def display(n):
    if n > 5:
        return
    
    print(n)
    display(n + 1)

display(1)
# Output: 1 2 3 4 5 (each on a new line)

# Q-2 print numbers 3,2,1
def count (n):
    if n == 0:    
        return
    print(n)
    count (n-1)
    
count(3)

# Q-3 Fibonacci series n = 10
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

n = 10

for i in range(n):
    print(fibonacci(i), end=" ")

# Q-4 factorial of 5

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))

# Q- 5 find squares of lst = [1, 2, 3, 4]

def square(numbers):
    if len(numbers) == 0:
        return []
    else:
        return [numbers[0] ** 2] + square(numbers[1:])

numbers = [1, 2, 3, 4]

print(square(numbers))

# Q-6 to find even numbers from lst = [1, 2, 3, 4, 5, 6]

def even_numbers(numbers):
    if len(numbers) == 0:
        return []
    
    if numbers[0] % 2 == 0:
        return [numbers[0]] + even_numbers(numbers[1:])
    else:
        return even_numbers(numbers[1:])

numbers = [1, 2, 3, 4, 5, 6]

print(even_numbers(numbers))

# Q-7 find total of lst = [1, 2, 3, 4, 5] 

def total(lst):
    if len(lst) == 0:
        return 0
    else:
        return lst[0] + total(lst[1:])

lst = [1, 2, 3, 4, 5]

print(total(lst))




    
