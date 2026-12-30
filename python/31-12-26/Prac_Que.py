# 1.Prime Checker — Write a function is_prime(n) that returns True or False. Use a loop to check divisibility and a condition to decide.

# def is_prime(n):
#     if n <= 1:
#         print("Not Prime Number")

#     elif n <= 3:
#         print("Prime Number")

#     else:
#         prime = True
#         for i in range(2, n):
#             if n % i == 0:
#                 prime = False
#         if prime:
#             return True
#         else:
#             return False

# p = is_prime(2)
# p



# 2.Sum of Even Numbers — Write a function sum_evens(nums) that takes a list and returns the sum of only the even numbers.

# def sum_even(nums):
#     add = 0
#     for i in nums:
#         if i % 2 == 0:
#             add += i
#     return add

# s = sum_even([1,2,3,4,5,6])
# print(s)





# 3.Count Vowels — Write a function count_vowels(word) that loops through each character of a string and counts how many are vowels (a, e, i, o, u).

# def count_vowels(sen):
#     vowels = ["a", "e", "i", "o", "u"]
#     count = 0
#     for i in sen:
#         if i in vowels:
#             count += 1
#     return count

# c = count_vowels("Ketan Madhukar Geed")
# print(c)





# 4.Find Second Largest (you already saw this one!) — Write a function second_largest(nums) that returns the second largest number in a list without using sort() or max().

# def second_lar(nums):
#     lar = 0
#     s_lar = 0

#     for i in nums:
#         if i > lar:
#             s_lar = lar
#             lar = i
#         elif i > s_lar :
#             s_lar = i
#     return s_lar
# s = second_lar([2, 3, 4, 5])
# print(s)




# 5.FizzBuzz — Write a function fizzbuzz(n) that loops from 1 to n and prints "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for both, and the number otherwise.


# def fizzbuzz(n):
#     for i in range(1, n+1):
#         if i % 3 == 0 and i % 5 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)

# fb = fizzbuzz(50)
# fb





# 6.Reverse Without Slicing — Write a function reverse_string(s) that reverses a string using a loop (no s[::-1]), building the result character by character with a condition to handle empty strings.

# def reverse_string(s):
#     result = ""
#     for i in s:
#         result = i + result   
#     return result

# r = reverse_string("ketan")
# print(r)
        



# 7.Count Occurrences — Write a function count_occurrences(nums, target) that loops through a list and counts how many times target appears, returning 0 if not found.

# def count_occurences(nums, target):
#     count = 0
#     for i in nums:
#         if i == target:
#             count += 1
#     return count

# c = count_occurences([2,3,4,4,5,6,2,2], 2)
# print(c)



# 8.Grade Classifier in a Loop — Write a function classify_grades(scores) that takes a list of scores and returns a list of grades ("A", "B", "C", "F") using if/elif conditions inside a loop over scores.


# def grade_classifier(scores):
#     score = []
#     for i in scores:
#         if i > 90 :
#             score.append("A")
#         elif i > 80:
#             score.append("B")
#         elif i > 70:
#             score.append("C")
#         elif i > 60:
#             score.append("D")
#         elif i > 40:
#             score.append("Pass")
#         else:
#             score.append("Fail")
#     return score

# g = grade_classifier([24, 89, 99, 56, 78, 35, 47, 72, 88])
# print(g)




# 9.First Negative Number — Write a function first_negative(nums) that loops through a list and returns the first negative number found, or None if there isn't one.

# def first_neg(nums):
#     result = 0
#     for i in nums:
#         if i < 0:
#             result = i
#             break
#     else:
#         return None
#     return result

# f = first_neg([2, 4, -2, 6, 7])
# print(f)
            
        

# 10.Palindrome Checker (manual) — Write a function is_palindrome(s) that checks if a string reads the same forwards and backwards, using a loop that compares characters from both ends and a condition to break early if a mismatch is found.

# def is_palindrome(s):
#     if s[:] == s[::-1]:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# d = is_palindrome("lola")
# d