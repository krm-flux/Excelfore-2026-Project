def calc(operation, a, b):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a-b
    elif operation == "*":
        return a*b
    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError("division by zero")
        else:
            return a/b
    elif operation == "^":
        return a**b
    elif operation == "%":
        return round((a/b)*100,2)
x=int(input("Enter a number:"))
operator = input("Enter operator:")
y=int(input("Enter the second number:"))
print(calc(operator,x,y))