def add(x,y):
    print("Result",x+y)

def sub(x,y):
    print("Result",x-y)

def prod(x,y):
    print("Result",x*y)

def div(x,y):
    if y == 0:
        print("Error:Cannot be divided by zero!")
    else:
        print("Result",x/y)

x = int(input("Enter the first number"))
y = int(input("Enter the second number"))

operation = input("Choose the operation(+, -, *, /) : ")

if operation == "+":
    add(x,y)
elif operation == "-":
    sub(x,y)
elif operation == "*":
    prod(x,y)
elif operation == "/":
    div(x,y)
else:
    print("INVALID OPERATION SELECTED")