list_of_lists1 = [[1, 3], [5, 7], [9, 11], [13, 15, 17]]
list_of_lists2 = [[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]
count1 = sum(1 for item in list_of_lists1 if isinstance(item, list))
count2 = sum(1 for item in list_of_lists2 if isinstance(item, list))
print("Original list:")
print(list_of_lists1)
print("Number of lists in said list of lists:")
print(count1)
print("Original list:")
print(list_of_lists2)
print("Number of lists in said list of lists:")
print(count2)   