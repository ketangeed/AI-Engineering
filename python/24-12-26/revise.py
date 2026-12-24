def add (a, b):
    return a+b

def sub (a, b):
    return a-b

def mul (a, b):
    return a*b

def div (a, b):
    return a/b


while True:
    op = input("Enter the operation (+, -, *, /) or Quit = ")

    if op.upper() == "QUIT":
        break

    n1 = int(input("Enter the First Number : "))
    n2 = int(input("Enter the Second Number : "))

    
    if op == "+":
        print(add(n1, n2))
    elif op == "-":
        print(sub(n1, n2))
    elif op == "*":
        print(mul(n1, n2))
    elif op ==  "/":
        print(div(n1, n2))


    
import random

num = random.randint(1, 10)

while True:
    ask = int(input("Guess the number between(1 to 10) : "))

    if ask > num :
        print("Too High")
    elif ask < num :
        print("Too Low")
    else:
        print(f"{ask} is Correct Guess....")
        break