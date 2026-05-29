tuple_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
new_tuple_list = [t[:-1] + (100,) for t in tuple_list]
print(new_tuple_list)