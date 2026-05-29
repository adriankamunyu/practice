tuple_list = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
new_tuple_list = [t for t in tuple_list if t]
print(new_tuple_list)