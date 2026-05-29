numbers = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
rounded_numbers = [round(num) for num in numbers]
min_value = min(rounded_numbers)
max_value = max(rounded_numbers)
multiplied_numbers = [num * 5 for num in rounded_numbers]
unique_numbers = sorted(set(multiplied_numbers))
print("Minimum value:", min_value)
print("Maximum value:", max_value)
print("Result:")
print(" ".join(str(num) for num in unique_numbers))