# # Write square(n) so it returns n**2. Then use a for loop to print the squares of 1 through 5 — by calling square(i) each time, not rewriting i**2 inline.

# def sqr(n):
#     return n**2

# for i in range(1, 6):
#     print(sqr(i))


# # Go back to your is_even loop from earlier — rewrite it so the loop actually calls is_even(i) instead of re-checking i % 2 == 0 directly, and prints something like f"{i} is even" / f"{i} is odd" based on what the function returns.

# def is_even(i):
#     if i % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# for i in range(1, 11):
#     print(is_even(i))


# # Fix your shout(text) function so it returns the uppercased string + "!!!" instead of printing it. Then call it in a for loop over ["hello", "python", "data"] and print each result.


# def shout(text):
#     return f"{text.upper()}" + " !!!" 

# list = ["hello", "python", "data"]

# for i in list:
#     print(shout(i))



def tup(a):
    result = []
    result.append(min(a))
    result.append(max(a))
    return result

b = tup([1,2,3,4,5])


