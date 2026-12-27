def add (a, b):
    return a + b

def sub (a, b):
    return a - b

def mul (a, b):
    return a * b

def div (a, b):
    return a / b

while True :
    ask_op = input("Enter the Operation (+, -, *, /) or Quit : ")

    if ask_op.upper() == "QUIT":
        break

    num_1 = int(input("Enter the first Number : "))
    num_2 = int(input("Enter the Second Number : "))


    if ask_op == "+":
        print(add(num_1, num_2))

    elif ask_op == "-":
        print(sub(num_1, num_2))

    elif ask_op == "*":
        print(mul(num_1, num_2))

    elif ask_op == "/":
        if num_2 == 0:
            print("Cannot divided by zero..")
        else:
            print(div(num_1, num_2))
    
