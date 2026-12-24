# Coding problem: Write a function remove_duplicates(lst) that removes duplicate values from a list while preserving the original order (don't just use set(lst) — that loses order). Example: remove_duplicates([3, 1, 3, 2, 1]) → [3, 1, 2].

# l = [3, 1, 3, 2, 1]

# def remove_dup(lst):
#     seen = []

#     for item in lst:
#         if item not in seen:
#             seen.append(item)
#     return seen

# a = remove_dup(l)
# print(a)



# data = [5, 10, 15, 20, 25, 30, 35]
# print(data[:-6:-2])

# 4. Coding problem: Write most_frequent(lst) that returns the most common value in a list, without using a dictionary or Counter (just list methods like .count()). On a tie, return whichever value appears first in the list.


# Coding problem (watch the trap): Write reverse_without_mutating(lst) that returns a new, reversed list, leaving the original list's order completely untouched. Then write 2-3 lines showing the original is unchanged after calling it.

# def reverse_without_mutating(lst):
#     new_lst = lst.copy()
#     new_lst = new_lst[::-1]

#     print(lst)
#     print(new_lst)
          
# reverse_without_mutating([1,2,3,4,5])



# Problem: Write a function add_bonus(marks, bonus) that adds bonus marks to every value in the list, modifying the original list the caller passed in (not returning a new one).



def add_bonus(marks, bonus):
    for i in range(len(marks)):
        marks[i] += bonus


m = [10, 20, 30, 40]
add_bonus(m, 30)
print(m)




# Problem: Write a function cap_marks(marks, max_marks) that goes through the list in place and clips down any value greater than max_marks to exactly max_marks — leaving values that are already within the limit untouched.
# Example: cap_marks([45, 105, 98, 110], 100) → the original list should become [45, 100, 98, 100].

def cap_marks(marks, max_marks):
    for m in marks:
        if m > 100:
            