# nums = [23, 67, 12, 89, 45]

# big = 0
# for i in nums:
#     if i > big:
#         big = i
# print(big)


# items = [1, 2, 2, 3, 4, 4, 4, 5]
# dup = []
# for i in items:
#     count = 0
#     for j in items:
#         if i == j:
#             count += 1
#     if count > 1 and i not in dup:
#         dup.append(i)
# print(dup)





# nums = [34, 12, 78, 5, 60]
# small = nums[0]
# for i in nums:
#     if i < small :
#         small = i
# print(small)



# count = 0
# for i in range(1, 51):
#     if i < 2 :
#         print(f"{i} Not a Prime Number ..")
#         continue

#     is_prime = True
#     for j in range(2, i):
#         if i % j == 0:
#             is_prime = False
#             break

#     if is_prime:
#         print(f"{i} is Prime Number")
#         count += 1
#     else:
#         print("Not a Prime Number")
# print(count)



# items = [1, 2, 2, 3, 4, 4, 4, 5]

# new_l = []

# for i in items:
#     if i not in new_l:
#         new_l.append(i)
# print(new_l)


nums = [23, 67, 12, 89, 45] 
lar = 0
s_lar = 0
for i in nums:
    if i > lar :
        lar = i
    for j in nums:
        if j > s_lar and s_lar < lar:
            s_lar = j
print(lar)
print(s_lar)