# Question 101
# number = input("number = ")
# target = int(input("target = "))
# for i in range(len(number)):
#     curr_target = target - int(number[i])
#     for j in range(i+1,len(number)):
#         if j!=i and int(number[j])==curr_target:
#             print(number[i], number[j])


# Question 102
# number = input("number = ")
# D = int(input("D = "))
# for i in range(len(number)):
#     for j in range(i+1,len(number)):
#         if abs(int(number[i]) - int(number[j]))==D:
#             print(number[i], number[j])


# Question 103
# import math
# num = int(input())
# n1 = num
# nums_done = ""
# for i in range(int(math.log10(num))+1):
#     curr = n1%10
#     count = 0
#     n2 = num
#     for j in range(int(math.log10(num))+1):
#         if n2%10==curr and f"{n2%10}" not in nums_done:
#             count+=1
#         n2//=10
#     if count>1:
#         print(curr)
#     nums_done += str(curr)
#     n1//=10


# Question 104
# n = input("number = ")
# count = 0
# for i in range(len(n)):
#     for j in range(i + 1, len(n)):
#         if n[i] == n[j]:
#             count += 1
# print(count)


# Question 105
# first = input("first = ")
# second = input("second = ")
# chars_done = ""
# for i in first:
#     count = 0
#     for j in second:
#         if i==j:
#             count+=1
#     if count>=1 and i not in chars_done:
#         print(i)
#     chars_done += i


# Question 106
# first = input("first = ")
# second = input("second = ")
# has_common_char = False
# for i in first:
#     for j in second:
#         if i==j:
#             has_common_char = True
# print(has_common_char)


# Question 107
# rows = int(input("rows = "))
# seats_per_row = int(input("seats per row = "))
# for i in range(1,rows+1):
#     print(end=f"Row {i}: ")
#     for j in range(1,seats_per_row+1):
#         print(j,end=" ")
#     print()


# Question 108
# S = int(input("Students = "))
# T = int(input("Tests = "))
# class_total = 0
# for i in range(1,S+1):
#     total = 0
#     for j in range(T):
#         total += int(input("Marks = "))
#     class_total += total
#     print(f"Student {i} total: {total}")
# print(f"Class total: {class_total}")


# Question 109
# D = int(input("Days = "))
# S = int(input("Stations = "))
# res = ""
# for i in range(1,D+1):
#     total = 0
#     for j in range(S):
#         total += int(input("Measurements = "))
#     res += f"Days {i} total: {total}\n"
# print(res)


# Question 110
# G = int(input("Groups = "))
# K = int(input("Numbers per group = "))
# res = ""
# for i in range(G):
#     curr_max = 0
#     for j in range(K):
#         num = int(input("Numbers in order: "))
#         curr_max = num if num>curr_max else curr_max
#     res += f"{curr_max}\n"
# print(res)


# Question 111
# g1 = g2 = ""
# res1 = "Group sums: "
# res2 = "Position sums: "
# for i in range(1,3):
#     total = 0
#     print(f"Group {i}:")
#     for j in range(3):
#         val = input()
#         if i==1:
#             g1 += val
#         else:
#             g2 += val
#         total += int(val)
#     res1 += f"{total} "
# for k in range(3):
#     res2 += f"{int(g1[k]) + int(g2[k])} "
# print(res1)
# print(res2)


# Question 112
# N = int(input("N = "))
# for i in range(1,N+1):
#     for j in range(1,N+1):
#         print(i+j, end=" ")
#     print()


# Question 113
# N = int(input("N = "))
# count = 0
# print("Number:")
# for i in range(N):
#     num = int(input())
#     if num==0:
#         count += 1
# print(count)


# Question 114
# R = int(input("R = "))
# C = int(input("C = "))
# for i in range(R):
#     for j in range(C):
#         print(end=f"({i}, {j}) ")
#     print()


# Question 115
# text = "aaaa"
# pattern = "aa"
# for i in range(len(text)-len(pattern)+1):
#     s = text[i:i+len(pattern)]
#     if s==pattern:
#         print(i, end=" ")


# Question 116
# s = input("s = ")
# count = 0
# for i in range(len(s)):
#     for j in range(len(s)):
#         if s[i]==s[j] and i<j:
#             count+=1
# print(count)


# Question 117
# first = input("first = ")
# second = input("second = ")
# unique_chars_first = unique_chars_second = ""
# are_anagrams = False
# if len(first) == len(second):
#     for i in range(len(first)):
#         unique_chars_first += first[i] if first[i] not in unique_chars_first else ""
#         unique_chars_second += second[i] if second[i] not in unique_chars_second else ""
#     if len(unique_chars_first)==len(unique_chars_second):
#         are_anagrams = True
#         for j in unique_chars_first:
#             count_first = count_second = 0
#             for k in first:
#                 if k==j:
#                     count_first += 1
#             for l in second:
#                 if l==j:
#                     count_second += 1
#             if count_first!=count_second:
#                 are_anagrams = False
#     print(are_anagrams)
# else:
#     print(are_anagrams)


# Question 118
# s = input("s = ")
# unique_chars = ""
# for i in s:
#     unique_chars += i if i not in unique_chars else ""
# for j in unique_chars:
#     count=0
#     for k in s:
#         if k==j:
#             count+=1
#     print(f"{j}: {count}")


# Question 119
# s = input("s = ") + " "
# count = 1
# for i in range(len(s)-1):
#     if s[i] == s[i+1]:
#         count+=1
#     elif count>1:
#         print(f"{s[i]}: {count}")
#         count = 1
#     else:
#         count = 1


# Question 120
# first = input("first = ")
# second = input("second = ")
# count = 0
# for i in range(len(first)):
#     if first[i]!= second[i]:
#         count += 1
# print(count)
