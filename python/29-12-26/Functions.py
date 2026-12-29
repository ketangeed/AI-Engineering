# nums = [23, 67, 12, 89, 45]

# big = 0
# for i in nums:
#     if i > big:
#         big = i
# print(big)


items = [1, 2, 2, 3, 4, 4, 4, 5]
dup = []

for i in items:
    count = 0
    for j in items:
        if i == j:
            count += 1
    if count > 1 and i not in dup:
        dup.append(i)

print(dup)



num = int(input("Enter the Number : "))

if num <= 1:
    print("Not a Prime Number : ")

    