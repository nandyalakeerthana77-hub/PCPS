def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("1. Addition =", add(a, b))
print("2. Subtraction =", sub(a, b))
print("3. Multiplication =", mul(a, b))
print("4. Division =", div(a, b))
