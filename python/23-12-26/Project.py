# # Write a while loop that picks a secret number (hardcode it, e.g. secret = 7), then repeatedly asks the user to guess, printing "Too high", "Too low", or "Correct!" — and stops once they guess right. (This is directly the Number Guessing Game from today's plan.)


# while True:
#     secret = 7

#     ask = int(input("Enter the number : "))

#     if ask > secret:
#         print("Too High")
#     elif ask < secret:
#         print("Too Low")
#     elif ask == secret:
#         print("Correct")
#         break



# # Write a loop that keeps asking the user to type a word, prints it in uppercase, and stops when they type "quit" — case-insensitive (Quit, QUIT, quit should all work).


# while True:
#     ask_w = input("Enter a WORD : ")
#     print(ask_w.upper())

#     if ask_w.upper() == "QUIT":
#         break




# #  Calculator...


# def add(a, b):
#     return a + b

# def sub(a, b):
#     return a - b

# def mul(a, b):
#     return a * b

# def div(a, b):
#     return a / b


# while True:
#     op = input("Enter operator (+, -, *, /) or type 'quit' to stop: ")

#     if op.upper() == "QUIT":
#             break

#     num1 = float(input("Enter the first number : "))
#     num2 = float(input("Enter the second number : "))

    

#     if op == "+":
#         result = add(num1, num2)
#         print(f"{num1} {op} {num2} = {result}")

#     elif op == "-":
#         result = sub(num1, num2)
#         print(f"{num1} {op} {num2} = {result}")

#     elif op == "*":
#         result = mul(num1, num2)
#         print(f"{num1} {op} {num2} = {result}")

#     elif op == "/":
#         if num2 == 0:
#             print("Cannot divide by zero...")
#         else:
#             result = div(num1, num2)
#             print(f"{num1} {op} {num2} = {result}")




# Number Gussing Game...

# import random

# num = random.randint(1,100)

# count = 0
# while True:

#     ask = int(input("Guess a number between 1 to 100 : "))
#     count += 1

#     if ask > num:
#         print("Too High")

#     elif ask < num:
#         print("Too Low")

#     elif ask == num:
#         print("You Got It Right...")
#         print(count)
#         break



# ATM 

balance = 1000

def deposit(balance, amount):
    return balance + amount

def withdraw(balance, amount):
    return balance - amount

while True:

    ask = int(input("Choose an option (\n1 - Show Balance, \n2 - deposit,\n3 - withdraw,\n4 - quit) : "))



    if ask == 1:
        print(balance)


    elif ask == 2 :
        ask_amt = float(input("Enter the amount to deposit : "))
        result = deposit(balance, ask_amt)
        print(f"your current balance is  {result}")
        balance = result


    elif ask == 3 :
        ask_amt = float(input("Enter the amount to withdraw : "))
        if ask_amt > balance:
            print("Enter valid amount")

        else:
            result = withdraw(balance, ask_amt)
            print(f"your current balance is  {result}")
            balance = result


    elif ask == 4:
        break
