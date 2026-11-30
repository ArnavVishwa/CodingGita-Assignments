# Question 91
# N = int(input("N = "))
# a = 0
# b = 1
# term = 0
# while term<=N:
#     print(term, end=" ")
#     a = b
#     b = term
#     term = a+b


# Question 92
# N = int(input("N = "))
# i = 2
# while i<=N:
#     j = 2
#     while j<i:
#         if i%j==0:
#             break
#         j+=1
#     else:
#         print(i, end=" ")
#     i+=1


# Question 93
# N = int(input("N = "))
# i = 0
# while i<=N:
#     j = i
#     total = 0
#     while j>0:
#         total += (j%10) ** len(str(i))
#         j//=10
#     if total == i:
#         print(i, end=" ")
#     i+=1


# Question 94
# N = int(input("N = "))
# i = 1
# while i<=N:
#     j = 1
#     total = 0
#     while j < i:
#         total += j if i%j==0 else 0
#         j+=1
#     if total == i:
#         print(i, end=" ")
#     i+=1


# Question 95
# N = int(input("N = "))
# a = 1
# b = N-a
# while a<b:
#     print(f"{a} + {b}")
#     a+=1
#     b = N-a


# Question 96
# S = int(input("S = "))
# i = 10
# while i<100:
#     j = i
#     total = 0
#     while j > 0:
#         total += j%10
#         j//=10
#     if total == S:
#         print(i, end=" ")
#     i+=1


# Question 97
# A = int(input("A = "))
# B = int(input("B = "))
# lowest = min(A, B)
# i = 1
# while i <= lowest:
#     if (A%i==0 and B%i==0):
#         print(i ,end=" ")
#     i+=1


# Question 98
# N = int(input("N = "))
# b = 1
# does_exist = False
# while b<=N:
#     i = 2
#     while i<b:
#         if b%i==0:
#             break
#         i+=1
#     else:
#         a = N / b
#         if a%1 == 0 and a<=b and a>1:
#             j = 2
#             while j<a:
#                 if a%j==0:
#                     break
#                 j+=1
#             else:
#                 does_exist = True
#                 print(f"{int(a)} * {b}")
#     b+=1
# if not does_exist:
#     print("No prime factor pair")
