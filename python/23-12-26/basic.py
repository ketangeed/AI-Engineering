# # Take a person's name and age via input(), and print f"{name} will turn {age+1} next year."


# name = input("Enter your Name : ")
# age = int(input("Enter your age : "))

# print(f"{name} will turn {age+1} next year.")



# # Take two numbers as input, cast them to float, and print their sum, difference, and product using f-strings.


# num_1 = int(input("Enter first number : "))
# num_2 = int(input("Enter second number : "))

# num_1 = float(num_1)
# num_2 = float(num_2)

# print("sum = ", num_1 + num_2)
# print("sub = ", num_1 - num_2)
# print("Mul = ", num_1 * num_2)
# print("div = ", num_1 / num_2)



# # Write a function is_even(n) that returns True/False using %. Test it in a loop for numbers 1–10, printing each with "even" or "odd".

# def is_even(n):
#     if n % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# a = is_even(9)
# print(a)


# for i in range(1,11):
#     if i % 2 == 0:
#         print("True")
#     else:
#         print("False")



# # Write a function grade(score) that uses if/elif/else to return a letter grade (A/B/C/F) for a given score.


# def grade(score):
#     if score >= 90:
#         return "A"
#     elif score >= 80:
#         return "B"
#     elif score >= 70:
#         return "C"
#     elif score >= 60:
#         return "D"
#     else:
#         return "Fail"

# mark = grade(78)
# print(mark)



# # Using a while loop, keep asking the user for a number until they type "stop", and print the running total so far after each entry.

# count = 0
# while True:
#     a = input("Enter the Number : ")
    
#     count += 1
    
#     if a == "Stop":
#         print(count)
#         break
#     print(a)


    
# # Write a function shout(text) that returns the string in uppercase with "!!!" appended, and call it on 3 different strings in a for loop.

# def shout(text):
#     print(f"{text.upper()}" + " !!!")

# n = shout("ketan")
# n

# Write a program that asks for a temperature in Fahrenheit (could be typed as 98.6 or 98), casts it correctly, converts it to Celsius with C = (F - 32) * 5/9, and prints the result to 2 decimal places using an f-string format spec (f"{value:.2f}").

temp = float(input("Enter the Temperature in Fahrenheit : "))

celsius = (temp - 32) * 5/9

print(f"{celsius:.2f}")


# Write a function to_number(s) that takes a string and decides for itself whether to return an int or a float: if s contains a ".", cast to float; otherwise cast to int. Test it on "42" and "42.5" and print both results with their type().

def to_number(s):
    if "." in s:
        return float(s)
    else:
        return int(s)

val = to_number("78.89")
print(val, type(val))

val_2 = to_number("78")
print(val_2, type(val_2))