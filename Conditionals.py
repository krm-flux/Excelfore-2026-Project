#if and else statement
age = 20
if age >= 18:
    print("You are legally an adult.")
else:
    print("Not an adult.")

#switch statement
age=int(input("Enter your age: "))
match age:
    case x if x>=18:
        print("You are an adult")
    case x if x<18:
        print("Not an adult.")