# Question 10
# numbers = [3, 8, 1, 6, 9, 4]
# even_list = []
# odd_list = []
# for num in numbers:
#     if num%2==0:
#         even_list += [num]
#     else:
#         odd_list += [num]
# print("Even list:", even_list)
# print("Odd list:", odd_list)


# Question 11
# numbers = [14, 5, 29, -3, 18, 10]
# smallest = largest = numbers[0]
# for num in numbers:
#     if num>largest:
#         largest = num
#     if num<smallest:
#         smallest = num
# print("Largest:", largest)
# print("Smallest:", smallest)


# Question 12
# first = [1, 2, 3, 2, 1]
# second = [1, 2, 2, 3]
# is_palindrome = True
# for i in range(len(first)//2):
#     if first[i] != first[len(first)-i-1]:
#         is_palindrome = False
#         break
# print("First list is a palindrome:", is_palindrome)
# is_palindrome = True
# for j in range(len(second)//2):
#     if first[j] != first[len(second)-j-1]:
#         is_palindrome = False
#         break
# print("Second list is a palindrome:", is_palindrome)


# Question 13
# first = [10, 20, 30, 40]
# second = [10, 20, 30, 40]
# third = [10, 20, 40, 30]
# print("first == second:", first == second)
# print("first == third:", first == third)
# print("second == third:", second == third)


# Question 14
# first = []
# second = []
# third = first
# print("first == second:", first == second)
# print("first is second:", first is second)
# print("first == third:", first == third)
# print("first is third:", first is third)

# == checks whether values are equal and is checks whether two variables refer to the same object


# Question 15
# numbers = [2, 4, 2, 5, 4, 6, 5, 7]
# new_numbers=[]
# for i in numbers:
#     new_numbers += [i] if i not in new_numbers else []
# print("Original list:", numbers)
# print("List without duplicates:", new_numbers)
