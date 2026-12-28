# name = "Ketan"
# print(name)
# print(type(name))

# name2 = "DataScience"
# print(name2[0], name2[-1])


# name3 = "PyMaster"
# print(name3[-3])

# name4 = "PROGRAMMING"
# print(name4[3:7])

# name5 = "India"
# print(name5[::-5])

# name6 = "I love Python programming"

# if "PYTHON" in name6.upper():
#     print("Present")
# else:
#     print("Not Present")



# fname = "Hello"
# lname = "World"

# full = fname + " " + lname
# print(full)


# line = "*" * 20
# print(line)

# alt_char = "ABCDEFGHIJ"

# print(alt_char[::2])

# name = "Pymaster India"
# print(name[-5:])

# # name[0] = "x"
# # print(name)

# print("he said \"hello\"")

# print("c:\\user")

# print(name2[1:-1])
# print(name3[1:-1])
# print(name4[1:-1])

# st = "PYTHON"
# print(st[-3:-8])



# word = "pymaster india"
# u_word = word.upper()
# print(u_word)
# t_word = word.title()
# print(t_word)

# word1 = " clean this "
# print(len(word1))

# c_word1 = word1.strip()
# print(c_word1, len(c_word1))

# a = "12345"
# print(a.isdigit())
# b = "hello123"
# print(b.isalpha())


# sen = "This is bad code with bad habits"
# print(sen.replace("bad", "good"))

# sen2 = "one:two:three"
# print(sen2.split(":"))

# sen3 = ['Python', 'is', 'fun']
# print(" ".join(sen3))

# sen4 = "Python"

# print(sen4.startswith("Py") and sen4.endswith("on"))



# print("7".zfill(4))

# x = "Ketan"
# y = 99

# print(f"My name is {x} and my score is {y:2f}")



# sen5 = "Pymaster India"
# print(sen5.find("India"), sen5.index("India"))

# w = "banana"
# print(w.count("an"))
# print(w.count("a"))

# sen6 = "Rajeev,25,Varanasi,Python"
# sen7 = sen6.split(",")
# print(sen7)

# for ch in sen7:
#     print(ch)

# s = "***hello world***"
# print(s.strip("*"))


# user = input("Enter a digit : ")
# if user.isdigit():
#     print(True)
# else:
#     print(False)

# word = "Pymaster India"
# print(word.swapcase())


# def ss(a, b):
#     result = a.find(b)
#     if result >= 0:
#         return True
#     else:
#         return False
     

# a = ss("concat", "cat")
# print(a)


# s = "a::b::c"
# r = s.split("::")
# print("|".join(r))


# def counts(string):
#     count = 0
#     vowels = ["a", "e", "i", "o", "u"]
#     for ch in  string:
#         if ch.lower() in vowels:
#             count += 1
#         else:
#             pass

#     return count

# s = counts("aaa")
# print(s)


# sen8 = input("Enter a word : ")

# print(sen8.istitle())



# def sen(string):
#     return string.split()

# sss = sen(" i am ketan ")
# print(sss)




# IF /ELIF/ ELSE

# marks = int(input("Enter the marks : "))

# if marks >= 90 :
#     print("Grade A")
# elif marks >= 80:
#     print("Grade B")
# elif marks >= 70:
#     print("Grade C")
# elif marks >= 60:
#     print("Grade D")
# else:
#     print("Fail")



# # Match Case 
# while True :
#     op = input("Enter the Operation (+, -, *, /) or Quit : ")
#     if op.upper() == "QUIT":
#             break
#     a = int(input("Enter the First number : "))
#     b = int(input("Enter the second number : "))

#     match op:
#         case "+":
#             print(a + b)
#         case "-":
#             print(a - b)
#         case "*":
#             print(a * b)
#         case "/":
#             print(a / b)
#         case _:
#             pass

    


# ask  = int(input("Enter the number : "))

# if ask > 0:
#     print("Positive")
# elif ask == 0:
#     print("Zero")
# else:
#     print("Negative")


# widrawal_amt = int(input("Enter the widrawal amount : "))
# balance : 20000

# if widrawal_amt <= balance:
#     print("Success")
# else:
#     print("inSufficient funds...")




# Looopsss
# num = int(input("Enter the number : "))

# for i in range(1, 11):
#     print(f"{num} * {i} = {num *i}")


# count = 5

# while count > 0:
#     print(count)
#     if count == 1:
#         print("Rocket Launch")
#     count -= 1


# result = 0
# for i in range(1, 101):
#     result += i
# print(result)


# for i in range(1,21):
#     if i % 2 == 0:
#         print(f"Even = {i}")
#     else:
#         continue



# n = int(input("Enter the Number between (1 to 100): "))

# if n <= 1:
#     print("Not a Prime Number..")

# elif n <= 3:
#     print("Prime Number...")

# else:
#     is_prime = True
#     for i in range(2, n):
#         if n % i == 0:
#             is_prime = False
#             break
#     print("Prime Number" if is_prime else "Not a Prime Num.")


# Fizz Buzzz

# for i in range(1, 101):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")

#     elif i % 3 == 0:
#         print("Fizz")

#     elif i % 5 == 0:
#         print("Buzz")

#     else:
#         print(i)



# numbers = [12, 45, 7, 23, 56, 89, 34, 18, 2, 67]

# result = 0
# for i in numbers:
#     result += i
# print("Sum is : ", result)
# print("Average is : ", result / len(numbers))


# big_num = 0
# for i in numbers:
#     if i > big_num:
#         big_num = i
# print(big_num)



# num = int(input("Enter the number : "))

# if num <= 1 :
#     print("Not a Prime Number")

# elif num <= 3:
#     print("Prime Number")

# else:
#     is_prime = True
#     for i in range(2, num):
#         if num % i == 0:
#             is_prime = False
#             break

#     print("Prime Number" if is_prime else "Not a Prime Number")


numbers = [1, 2, 3, 4, 4, 5,2, 1, 6]


count_dup = 0
for i in numbers:
    if 

