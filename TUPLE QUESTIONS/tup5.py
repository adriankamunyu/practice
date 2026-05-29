def sum_of_tuples(tuples_list):    return [sum(t) for t in tuples_list]
# Test the function with the provided examples
original_list_1 = [(1, 2), (2, 3), (3, 4)]
result_1 = sum_of_tuples(original_list_1)
print("Original list of tuples:")
print(original_list_1)
print("Sum of all the elements of each tuple stored inside the said list of tuples:")
print(result_1)
original_list_2 = [(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
result_2 = sum_of_tuples(original_list_2)
print("\nOriginal list of tuples:")
print(original_list_2)
print("Sum of all the elements of each tuple stored inside the said list of tuples:")
print(result_2)