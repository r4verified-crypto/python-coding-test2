def add(x,y):
    return x + y
def sub(x,y):
    return x - y
def multiply(x,y):
    return x * y
def divide(x,y):
    return x / y

try:
    num1 = float(input("enter a number:"))
    num2 = float(input("enter a number: "))


    print(f"add: {add(num1,num2)}")
    print(f"subtract: {sub(num1,num2)}")
    print(f"multiply: {multiply(num1,num2)}")
    if num1 or num2 == 0:
        raise ZeroDivisionError("cannot divide by zero")
except ValueError: 
    print("invalid input")
except ZeroDivisionError as e:
    print(e)





    