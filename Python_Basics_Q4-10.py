"""
Python Basics Assignment - Q4 to Q10
"""

# ============================================================
# Question 4: Write a Python program to take user's name as 
#             input and print a greeting message.
# ============================================================

name = input("Enter your name: ")
print("Hello, " + name + "! Welcome.")


# ============================================================
# Question 5: Write a Python program to check whether a number 
#             is even or odd using conditional statements.
# ============================================================

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"{number} is Even")
else:
    print(f"{number} is Odd")


# ============================================================
# Question 6: Write a Python program to print numbers from 1 
#             to 10 using a loop
# ============================================================

for i in range(1, 11):
    print(i)


# ============================================================
# Question 7: Create a list of five numbers and print the 
#             maximum number from the list.
# ============================================================

numbers = [12, 45, 7, 89, 23]
print("List:", numbers)
print("Maximum number:", max(numbers))


# ============================================================
# Question 8: Write a Python program to remove duplicate 
#             values from a list using a set.
# ============================================================

original_list = [1, 2, 2, 3, 4, 4, 5, 1]
unique_list = list(set(original_list))

print("Original list:", original_list)
print("List after removing duplicates:", unique_list)


# ============================================================
# Question 9: Write a function that returns the square of a number.
# ============================================================

def square(n):
    return n * n

print("Square of 5:", square(5))
print("Square of 9:", square(9))


# ============================================================
# Question 10: Write a Python program to count how many times 
#              a number appears in a list.
#               Example List
#               [2,3,4,2,5,2]
# ============================================================

def count_occurrences(lst, value):
    return lst.count(value)

example_list = [2, 3, 4, 2, 5, 2]
target_number = 2


occurrences = count_occurrences(example_list, target_number)
print(f"{target_number} appears {occurrences} times in {example_list}")


target_number = 4


occurrences = count_occurrences(example_list, target_number)
print(f"{target_number} appears {occurrences} times in {example_list}")



target_number = 3


occurrences = count_occurrences(example_list, target_number)
print(f"{target_number} appears {occurrences} times in {example_list}")


target_number = 5


occurrences = count_occurrences(example_list, target_number)
print(f"{target_number} appears {occurrences} times in {example_list}")