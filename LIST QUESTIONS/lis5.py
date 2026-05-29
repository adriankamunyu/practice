#Write a Python program to move all zero digits to the end of a given list of numbers.
numbers = [0, 1, 0, 3, 12]
non_zero_numbers = [num for num in numbers if num != 0]
zero_count = numbers.count(0)
result = non_zero_numbers + [0] * zero_count
print("List after moving zero digits to the end:", result)