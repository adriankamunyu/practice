def average_tuple_of_tuples(tuple_of_tuples):
    average_values = []
    for inner_tuple in tuple_of_tuples:
        average = sum(inner_tuple) / len(inner_tuple)
        average_values.append(average)
    return average_values
# Example usage
original_tuple = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
average_values = average_tuple_of_tuples(original_tuple)
print("Average value of the numbers of the said tuple of tuples:")
print(average_values)