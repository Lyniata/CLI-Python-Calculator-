def add(x, y):
    return x + y

def subtract(x, y):
    return (x - y)

def mutliplication(x , y):
    return(x * y)

def division(x, y):
    return(x/y)

def exponentiation(x, y):
    return(x ** y)

num1 = float(input("Enter first value: "))
operator = input("Enter operator (+,-,/,*,^): ")
num2 = float(input("Enter second value: "))

if operator == "+":
    print(add(num1, num2))

elif operator == "-":
    print(subtract(num1, num2))

elif operator == "*":
    print(mutliplication(num1, num2))

elif operator == "/":
    print(division(num1, num2)) if num2 != 0 else print("Error: Division by zero")
    

elif operator == "^":
    print(exponentiation(num1, num2))

else:
    print(f"{operator} is an invalid operator")
