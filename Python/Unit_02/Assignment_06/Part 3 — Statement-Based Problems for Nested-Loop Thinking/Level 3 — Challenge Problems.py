# Question 121
# N = int(input("N = "))
# for c in range(1,N+1):
#     for b in range(1,c):
#         for a in range(1,b):
#             if a**2 + b**2 == c**2:
#                 print(a,b,c)


# Question 122
# N = int(input("N = "))
# for i in range(2,N+1):
#     total = 0
#     for j in range(1,i):
#         if i%j==0:
#             total += j
#     if total == i:
#         print(i)


# Question 123
# N = int(input("N = "))
# for i in range(1,N+1):
#     for j in range(i,N+1):
#         print(i*j, end=" ")


# Question 124
# N = int(input("N = "))
# for i in range(2,N+1):
#     is_prime = True
#     for j in range(2,i):
#         if i%j==0:
#             is_prime = False
#     if is_prime:
#         target = N - i
#         for k in range(2,target):
#             if target%k==0:
#                 is_prime = False
#         if is_prime and i<=target:
#             print(i,target)


# Question 125
# N = int(input("N = "))
# row_sum = ""
# for i in range(1, N+1):
#     total = 0
#     for j in range(1, N+1):
#         print(i+j, end=" ")
#         total+= i+j
#     row_sum+= f"{total} "
#     print()
# print(f"Row sums: {row_sum}")


# Question 126
# N = int(input("N = "))
# peak_count = 0
# if N>=3:
#     print("Numbers:")
#     left = int(input())
#     mid = int(input())
#     right = int(input())
#     if mid>left and mid>right:
#         peak_count+=1
#     for i in range(1,(N-3)+1):
#         left = mid
#         mid = right
#         right = int(input())
#         if mid>left and mid>right:
#             peak_count+=1
#     print(f"Peaks: {peak_count}")
# else:
#     print("No peaks possible")


# Question 127
# import math
# N = int(input("N = "))
# length = math.floor(math.log10(N)+1)
# pair_count = 0
# N_reverse = 0
# N_copy = N
# for _ in range(length):
#     N_reverse = N_reverse*10 + N_copy % 10
#     N_copy //= 10
# N_copy = N_reverse
# for i in range(length):
#     digit_i = N_copy % (10**(i+1)) // (10**(i))
#     for j in range(i+1,length):
#         digit_j = N_copy % (10**(j+1)) // (10**(j))
#         current_sum = digit_i + digit_j
#         for k in range(i, length):
#             digit_k = N_copy % (10**(k+1)) // (10**(k))
#             start = j+1 if k==i else k+1 
#             for l in range(start, length):
#                 digit_l = N_copy % (10**(l+1)) // (10**(l))
#                 if current_sum == (digit_k + digit_l):
#                     pair_count+=1
# print(pair_count)


# Question 128
# N = int(input("N = "))
# for i in range(1,N+1):
#     for j in range(1,N+1):
#         print(abs(i-j), end=" ")
#     print()


# Question 129
# N = input("N = ")
# count = 0
# for i in range(1,len(N)-1):
#     if (int(N[i-1])<int(N[i])) and (int(N[i])>int(N[i+1])):
#         count += 1
# print(count)


# Question 130
# import math
# N = int(input("N = "))
# length = math.floor(math.log10(N)+1)
# pair_count = 0
# N_reverse = 0
# N_copy = N
# for _ in range(length):
#     N_reverse = N_reverse*10 + N_copy % 10
#     N_copy //= 10
# N_copy = N_reverse
# for i in range(length):
#     digit_i = N_copy % (10**(i+1)) // (10**(i))
#     for j in range(i+1, length):
#         digit_j = N_copy % (10**(j+1)) // (10**(j))
#         if digit_i < digit_j:
#             pair_count += 1
# print(pair_count)


# Question 131
# s = input("s = ")
# result = ""
# unique_chars = ""
# for ch in s:
#     unique_chars += ch if ch not in unique_chars else ""
# for i in unique_chars:
#     count = 0
#     for j in s:
#         if i==j:
#             count+=1
#     result += f"{i}{count}"
# print(result)