def calc(operator,a,b):
    match operator:
        case "+":
            return a+b
        case "-":
            return a-b
        case "*":
            return a*b
        case "/":
            if b == 0:
                raise ZeroDivisionError("division by zero")
            else:
                return a/b
        case "^":
            return a**b
        case "%":
            return round((a/b)*100,2)
        case _:
            return "Enter valid values"
x=int(input("enter number 1:"))
y=int(input("enter number 2:"))
operator=input("enter operator:")
a=calc(operator,x,y)
print(a)