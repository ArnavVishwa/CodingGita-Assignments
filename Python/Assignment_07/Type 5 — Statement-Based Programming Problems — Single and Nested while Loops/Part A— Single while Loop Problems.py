# Question 79
# N = int(input())
# i = 2
# if N<2:
#     print("Not Prime")
# else:
#     while i<N:
#         if N%i==0:
#             print("Not Prime")
#             break
#         i+=1
#     else:
#         print("Prime")


# Question 80
# A = int(input())
# B = int(input())
# min_num = A if A<B else B
# while True:
#     if A%min_num==0 and B%min_num==0:
#         print(min_num)
#         break
#     min_num-=1


# Question 81
# A = int(input())
# B = int(input())
# max_num = A if A>B else B
# while True:
#     if max_num%A==0 and max_num%B==0:
#         print(max_num)
#         break
#     max_num+=1


# Question 82
# N = int(input())
# i = 1
# total = 0
# while i<N:
#     if N%i==0:
#         total+=i
#     i+=1
# if total==N:
#     print("Perfect")
# else:
#     print("Not Perfect")


# Question 83
# N = int(input())
# N_copy = N
# factorial = 1
# i = 1
# total = 0
# while True:
#     digit = N_copy%10
#     if i<=digit:
#         factorial *= i
#         i+=1
#         continue
#     total+=factorial
#     factorial = 1
#     i = 1
#     N_copy//=10
#     if N_copy==0:
#         break
# if total == N:
#     print("Strong")
# else:
#     print("Not Strong")


# Question 84
# import math
# N = int(input())
# N_copy = N
# i = 1
# total = 0
# while i<=int(math.log10(N)+1):
#     total += (N_copy%10)**(int(math.log10(N)+1))
#     N_copy//=10
#     i+=1
# if total==N:
#     print("Armstrong")
# else:
#     print("Not Armstrong")


# Question 85



# Question 86
