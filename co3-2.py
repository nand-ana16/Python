#2.	Create a user-defined module to perform basic arithmetic operations. Import it into another  program to perform arithmetic operations on two numbers given as input.

# arith.py  

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

# arithmain.py
import arith

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", arith.add(a, b))
print("Subtraction:", arith.sub(a, b))
print("Multiplication:", arith.mul(a, b))
print("Division:", arith.div(a, b))

